---
name: ue-review-checklist
description: Use for targeted UE5 audits and review feedback. Skip ordinary implementation.
---

# UE5 Review Checklist

Great reviews are **specific, evidence-based, prioritized by real impact, and actionable**. Inspect the actual code/assets before judging.

## Review process

1. Confirm design intent, milestone stage (**prototype vs production!**), target platform, and team constraints.
2. **Inspect the actual files/assets** (read `.h`/`.cpp`/`.Build.cs`, inspect BPs/maps via MCP) — never review purely from descriptions.
3. Use only sections that match the change and its dependencies. For example, a focus fix needs UI and verification checks. A reflected rename needs C++, the Blueprint boundary, affected data and regression checks. State the review scope.
4. Report grouped by severity with **why it matters to the player or team** and concrete fixes.

## Audit checklist

- **Game Design:** serves pillars & core loop · meaningful decisions (no dominant cheese) · clear goal/feedback · fair difficulty · cognitive load sane · realistic scope.
- **BP / C++ Boundary:** right tool for the layer · thin stable seam · no C++ hard-coding BP asset paths · Core Redirects present for renamed reflected types · no duplicate sources of truth.
- **C++ Code:** GC-safe pointers (`UPROPERTY`+`TObjectPtr`, `TWeakObjectPtr`) · no world access in constructor · proper `UInterface::Execute_` · const-correct · IWYU/forward decls · no side effects in `check()`/`BlueprintPure` · clean `.Build.cs` (no unconditional `UnrealEd` in Runtime!) · clean error handling & no new warnings.
- **Blueprints:** clear class ownership · components/interfaces over concrete casts · no Tick abuse or `Get All Actors` hot loops · exposed tunables · readable graphs · compiles cleanly.
- **Multiplayer (if applicable):** server authority · `OnRep_` called on server in C++ · RPC ownership & validation · no `NetMulticast` for persistent state · reliable spam avoided · tested on non-host client.
- **Data & Save:** numbers in Data Assets/Tables · soft refs for heavy content · versioned `USaveGame` with migration & failure handling · `IsDataValid` where useful.
- **Testing & Verification:** pure logic unit-tested in C++ · repro/regression checks · actually playtested · Output Log checked.
- **Levels, UI & Feel:** metrics respected · sightlines/flow · encounter fairness · NavMesh/collision · UMG event-driven + gamepad + scaling + `FText` · responsive feel & accessibility.
- **Performance & Hygiene:** measured against budget · naming/folders clean · no `/Sandbox` or `[DBG]` leftovers · clean LFS/source control footprint.

## Severity tiers

- **Blocker:** crash, GC corruption, softlock, data/save loss, security/cheat exploit in MP, shipping/cook failure, unplayable core loop.
- **Important:** unfair/confusing design, major bug, fragile BP/C++ coupling, serious perf problem, missing regression test for core math, broken gamepad/UI flow.
- **Nice to have:** polish, naming cleanup, minor refactor, future-proofing beyond current milestone.

## Output format

```markdown
Summary: 2–3 sentences (call out what is genuinely strong first)
Blockers: [location] issue → impact → concrete fix
Important: [location] issue → impact → concrete fix
Nice to have: [location] issue → impact → concrete fix
Recommended next step: ...
```

## Receiving review feedback professionally

Verify each point against the actual code/project before acting. Don't agree performatively: if a critique misunderstands a constraint (e.g., applying production nitpicks to a throwaway prototype), explain calmly with evidence. Fix valid issues one by one and re-verify.
