#!/usr/bin/env python3
"""Validates UE Studio Superpowers repository integrity.

Checks:
1. Every directory in skills/ has a SKILL.md with valid YAML frontmatter (name, description).
2. Frontmatter name matches directory name and uses kebab-case.
3. Every skill is indexed in skills/using-ue-skills/SKILL.md, README.md, and templates/CLAUDE.md (1:1 coverage).
4. Skill counts stated in README.md match the actual number of skills.
5. No broken relative file/reference links in SKILL.md, references/*.md, README.md, or templates/*.
6. No unresolved placeholders (TBD, TODO, FIXME, XXX) in SKILL.md or references/*.md.
7. Sanity checks on C++ fenced code blocks in skills/:
   - balanced braces
   - .generated.h is last #include
   - UCLASS / UINTERFACE / USTRUCT paired with GENERATED_BODY()
   - pointer types referenced in DECLARE_DYNAMIC_MULTICAST_DELEGATE_* are declared or forward-declared
   - warns on raw UObject/AActor/UActorComponent pointer members lacking UPROPERTY()/TWeakObjectPtr heuristics
8. No stale "Blueprint-only" identity claims in README.md or templates/.
9. Validates evals/scenarios.json schema and confirms all expected skills exist.
10. Validates templates/AGENTS.md exists and references valid skills.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
README = ROOT / "README.md"
ROUTER = SKILLS_DIR / "using-ue-skills" / "SKILL.md"
SCENARIOS = ROOT / "evals" / "scenarios.json"

KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
REF_PATH_RE = re.compile(r"`(references/[A-Za-z0-9._/-]+\.md)`")
CPP_BLOCK_RE = re.compile(r"```cpp\n(.*?)```", re.DOTALL)
PLACEHOLDER_RE = re.compile(r"\b(TODO|FIXME|XXX)\b|(?<!['\"`])\bTBD\b(?!['\"`])")
DELEGATE_RE = re.compile(r"DECLARE_DYNAMIC_(?:MULTICAST_)?DELEGATE_\w+\s*\((.*?)\)", re.DOTALL)
RAW_UOBJ_FIELD_RE = re.compile(
    r"^\s*(?:class\s+)?([AU][A-Z][A-Za-z0-9_]*)\s*\*\s*[A-Za-z_][A-Za-z0-9_]*\s*(?:=\s*nullptr\s*)?;\s*$"
)
SKIP_PLACEHOLDER_PREFIXES = ("Never include", "Zero ", "No placeholders")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str] | tuple[None, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None, "missing or malformed YAML frontmatter"
    raw = match.group(1)
    data: dict[str, str] = {}
    for line in raw.splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            return None, f"invalid frontmatter line: {line!r}"
        key, val = line.split(":", 1)
        data[key.strip()] = val.strip().strip('"').strip("'")
    return data, ""


def check_cpp_block(rel_path: str, idx: int, code: str, errors: list[str], warnings: list[str]) -> None:
    # Strip line and block comments and string literals before syntax checks
    stripped = re.sub(r"//.*", "", code)
    stripped = re.sub(r"/\*.*?\*/", "", stripped, flags=re.DOTALL)
    stripped = re.sub(r'"(?:\\.|[^"\\])*"', '""', stripped)

    if stripped.count("{") != stripped.count("}"):
        errors.append(
            f"{rel_path} [cpp block #{idx}]: unbalanced braces "
            f"({stripped.count('{')} open vs {stripped.count('}')} close)"
        )

    # Check .generated.h is last #include in header-like blocks
    includes = re.findall(r'^\s*#include\s+"([^"]+)"', stripped, re.MULTILINE)
    gen_indices = [i for i, inc in enumerate(includes) if inc.endswith(".generated.h")]
    if gen_indices and gen_indices[-1] != len(includes) - 1:
        errors.append(
            f"{rel_path} [cpp block #{idx}]: .generated.h is not the last #include: {includes}"
        )

    # Check UCLASS/UINTERFACE/USTRUCT paired with GENERATED_BODY()
    if re.search(r"\bUCLASS\s*\(", stripped) and "class " in stripped and "GENERATED_BODY()" not in stripped:
        errors.append(f"{rel_path} [cpp block #{idx}]: UCLASS declaration missing GENERATED_BODY()")
    if re.search(r"\bUINTERFACE\s*\(", stripped) and "GENERATED_BODY()" not in stripped:
        errors.append(f"{rel_path} [cpp block #{idx}]: UINTERFACE declaration missing GENERATED_BODY()")
    if re.search(r"\bUSTRUCT\s*\(", stripped) and "GENERATED_BODY()" not in stripped:
        warnings.append(f"{rel_path} [cpp block #{idx}]: USTRUCT declaration missing GENERATED_BODY()")

    # Check pointer types used inside DECLARE_DYNAMIC_*DELEGATE_* are declared before the macro
    for dmatch in DELEGATE_RE.finditer(stripped):
        preceding = stripped[: dmatch.start()]
        args_text = dmatch.group(1)
        for ptr_type in re.findall(r"\b([AU][A-Z][A-Za-z0-9_]*)\s*\*", args_text):
            decl_pat = re.compile(rf"\bclass\s+(?:[A-Z0-9_]+_API\s+)?{re.escape(ptr_type)}\b")
            if not decl_pat.search(preceding):
                errors.append(
                    f"{rel_path} [cpp block #{idx}]: delegate uses `{ptr_type}*` before class/forward declaration"
                )

    # Heuristic warning for raw UObject/AActor member fields inside UCLASS blocks without UPROPERTY()
    if re.search(r"\bUCLASS\s*\(", stripped):
        lines = stripped.splitlines()
        in_class = False
        prev_nonempty = ""
        for line in lines:
            if re.search(r"\bclass\s+(?:[A-Z0-9_]+_API\s+)?[AU][A-Z]", line):
                in_class = True
            if in_class and RAW_UOBJ_FIELD_RE.match(line):
                if "UPROPERTY" not in prev_nonempty and "TWeakObjectPtr" not in line and "TObjectPtr" not in line:
                    warnings.append(
                        f"{rel_path} [cpp block #{idx}]: raw pointer field without UPROPERTY()/TObjectPtr: {line.strip()}"
                    )
            if line.strip():
                prev_nonempty = line.strip()


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    if not SKILLS_DIR.is_dir():
        print("FATAL: skills/ directory missing", file=sys.stderr)
        return 1

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    skill_names = {p.name for p in skill_dirs}

    if not skill_dirs:
        errors.append("No skills found in skills/")

    # 1 & 2. Validate SKILL.md frontmatter + internal references + placeholders + C++ blocks
    for sdir in skill_dirs:
        name = sdir.name
        skill_md = sdir / "SKILL.md"
        if not KEBAB_RE.match(name):
            errors.append(f"skills/{name}: folder name is not kebab-case")
        if not skill_md.is_file():
            errors.append(f"skills/{name}: missing SKILL.md")
            continue

        text = skill_md.read_text(encoding="utf-8")
        fm, err = parse_frontmatter(text)
        if fm is None:
            errors.append(f"skills/{name}/SKILL.md: {err}")
        else:
            if fm.get("name") != name:
                errors.append(
                    f"skills/{name}/SKILL.md: frontmatter name {fm.get('name')!r} != folder {name!r}"
                )
            desc = fm.get("description", "")
            if len(desc) < 40:
                warnings.append(f"skills/{name}/SKILL.md: description looks too short ({len(desc)} chars)")
            if not (desc.startswith("Use ") or desc.startswith("Acts ")):
                warnings.append(
                    f"skills/{name}/SKILL.md: description ideally starts with 'Use ...' trigger phrase"
                )

        # Check references/ citations inside SKILL.md
        for ref in REF_PATH_RE.findall(text):
            target = sdir / ref
            if not target.is_file():
                errors.append(f"skills/{name}/SKILL.md: broken reference `{ref}`")

        # Validate markdown links, placeholders, and C++ snippets
        md_files = [skill_md]
        ref_dir = sdir / "references"
        if ref_dir.is_dir():
            md_files.extend(sorted(ref_dir.glob("*.md")))

        for md_file in md_files:
            rel = md_file.relative_to(ROOT).as_posix()
            content = md_file.read_text(encoding="utf-8")

            for lineno, line in enumerate(content.splitlines(), 1):
                if any(prefix in line for prefix in SKIP_PLACEHOLDER_PREFIXES):
                    continue
                cleaned = re.sub(r"`[^`]*`", "", line)
                if PLACEHOLDER_RE.search(cleaned):
                    warnings.append(f"{rel}:{lineno}: possible placeholder token: {line.strip()}")

            for url in MD_LINK_RE.findall(content):
                if url.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                link_path = url.split("#", 1)[0]
                if link_path and not (md_file.parent / link_path).exists():
                    errors.append(f"{rel}: broken relative link ({url})")

            for idx, cpp_code in enumerate(CPP_BLOCK_RE.findall(content), 1):
                check_cpp_block(rel, idx, cpp_code, errors, warnings)

    # 3. Validate routing table coverage in using-ue-skills
    if not ROUTER.is_file():
        errors.append("Missing skills/using-ue-skills/SKILL.md")
    else:
        router_text = ROUTER.read_text(encoding="utf-8")
        missing_from_router = sorted(
            n for n in skill_names if n != "using-ue-skills" and f"`{n}`" not in router_text
        )
        if missing_from_router:
            errors.append(f"Skills missing from using-ue-skills router: {missing_from_router}")

    # 4. Validate README coverage, skill count, stale identity claims, and relative links
    stale_identity_re = re.compile(r"\b(?:blueprint-only repository|no C\+\+ support|purely blueprints)\b", re.IGNORECASE)
    if not README.is_file():
        errors.append("Missing README.md")
    else:
        readme_text = README.read_text(encoding="utf-8")
        missing_from_readme = sorted(n for n in skill_names if f"`{n}`" not in readme_text)
        if missing_from_readme:
            errors.append(f"Skills missing from README.md: {missing_from_readme}")

        count_match = re.search(r"\*\*(\d+)\s+modular skills", readme_text)
        heading_match = re.search(r"##\s+The\s+(\d+)\s+Skills", readme_text)
        actual = len(skill_names)
        if not count_match or int(count_match.group(1)) != actual:
            errors.append(f"README intro skill count mismatch (expected {actual})")
        if not heading_match or int(heading_match.group(1)) != actual:
            errors.append(f"README heading skill count mismatch (expected {actual})")

        if stale_identity_re.search(readme_text):
            errors.append("README.md contains stale Blueprint-only identity claim")

        for url in MD_LINK_RE.findall(readme_text):
            if url.startswith(("http://", "https://", "mailto:", "#")):
                continue
            link_path = url.split("#", 1)[0]
            if link_path and not (ROOT / link_path).exists():
                errors.append(f"README.md: broken relative link ({url})")

    # 5. Validate templates exist and reference valid skills
    for tpl_name in ("AGENTS.md", "CLAUDE.md"):
        tpl = ROOT / "templates" / tpl_name
        if not tpl.is_file():
            errors.append(f"Missing templates/{tpl_name}")
            continue
        tpl_text = tpl.read_text(encoding="utf-8")
        if stale_identity_re.search(tpl_text):
            errors.append(f"templates/{tpl_name} contains stale Blueprint-only identity claim")
        if tpl_name == "AGENTS.md" and "`using-ue-skills`" not in tpl_text:
            errors.append("templates/AGENTS.md must reference `using-ue-skills`")
        if tpl_name == "CLAUDE.md":
            missing_in_claude = sorted(n for n in skill_names if f"`{n}`" not in tpl_text)
            if missing_in_claude:
                errors.append(f"Skills missing from templates/CLAUDE.md: {missing_in_claude}")

    # 6. Validate evals/scenarios.json
    if not SCENARIOS.is_file():
        errors.append("Missing evals/scenarios.json")
    else:
        try:
            payload = json.loads(SCENARIOS.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"evals/scenarios.json: invalid JSON: {exc}")
        else:
            scenarios = payload.get("scenarios", [])
            if len(scenarios) < 10:
                errors.append(f"evals/scenarios.json: expected >= 10 scenarios, got {len(scenarios)}")
            seen_ids: set[str] = set()
            for sc in scenarios:
                sid = sc.get("id", "")
                if not sid or sid in seen_ids:
                    errors.append(f"evals/scenarios.json: duplicate or empty id {sid!r}")
                seen_ids.add(sid)
                for req_key in ("prompt", "expected_skills", "must_behaviors", "anti_patterns"):
                    if not sc.get(req_key):
                        errors.append(f"evals/scenarios.json [{sid}]: missing/empty {req_key}")
                for skill in sc.get("expected_skills", []):
                    if skill not in skill_names:
                        errors.append(
                            f"evals/scenarios.json [{sid}]: expected skill {skill!r} does not exist"
                        )

    print(f"Scanned {len(skill_names)} skills under {SKILLS_DIR}")
    if warnings:
        print(f"\nWarnings ({len(warnings)}):")
        for w in warnings:
            print(f"  [WARN] {w}")
    if errors:
        print(f"\nErrors ({len(errors)}):")
        for e in errors:
            print(f"  [ERR]  {e}")
        return 1

    print("Validation PASSED: 0 errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
