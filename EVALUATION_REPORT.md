# Evaluation Report — UE Studio Superpowers

## 2026-12-29 · Skill review and engine checks

### Engine verification

A disposable MyGame project used UE 5.8.4 (CL 58902052), Win64 Development Editor, MSVC 14.44.35230 and Windows SDK 10.0.22621.0. UnrealHeaderTool and UnrealBuildTool compiled the module with unity disabled. These are local checks. GitHub Actions runs repository and installer tests without an Unreal installation.

| Check | Observed result |
|---|---|
| [Architecture snippets](skills/ue-cpp-architecture/references/cpp-patterns-and-snippets.md) | Compiled the health component, interface and dispatch, encounter subsystem, weapon data asset and async mesh loader. The sample supplied the module, subsystem definitions, loader class and callbacks. Asset streaming and lifetime behavior were outside the run. |
| [Core Redirects](skills/ue-cpp-bp-integration/SKILL.md) | Saved a child Blueprint of OldHealthComp with HP set to 73 and a connected Hurt call. Removed the old class, rebuilt with the three redirects and reopened the saved asset. Parent became HealthComponent, CurrentHealth remained 73, and invoking the event reduced it to 65 via ApplyDamage. Enum redirects and placed instances were outside the test. |
| [Headless tests](skills/ue-cpp-testing-and-automation/SKILL.md) | The documented PowerShell command ran both combat tests successfully. The combined run matched four tests including Probe.Redirect and Probe.Migration, with four successes and exit 0. A separate Negative.Control test compared 1 with 2. Its report recorded one failure and the Windows process exited 255. |
| [Save migration](skills/ue-data-and-save-systems/references/save-migration.md) | Saved v1 before adding Charges, restarted after rebuilding and compared the compiled Blueprint event with the C++ helper. Both granted three charges once, preserved a spent v2 balance and left future data unchanged. The separate v2 slot reloaded with the expected counts. This exercised synchronous serialization. |
| [Door replication](skills/ue-multiplayer-and-replication/SKILL.md) | Ran separate local listen server and client processes with NullRHI. Both logs confirmed PktLag 100 ms. After the remote player joined, the host requested open twice. The callback logged once per role, with the client following about 115 ms later. This covers replicated state and the authority callback. Client request RPCs, packet loss, late joins and dedicated servers remain separate checks. |

The Windows install contained Build.bat and Mac/Build.sh. It omitted Linux/Build.sh. Only Windows builds ran. The editor also logged unrelated online service connection warnings. No packaged build, visual playtest or live MCP session was part of these checks.

### Live scenario comparison

Two independent agent runs each answered the same [14 prompts](evals/scenarios.json) using only the IDs and prompts from the evaluation file. One used commit `e180891`, the other the revised skill set. Each agent listed its selections per answer. Counts exclude the router and include the director when selected.

| Prompt | Before | Revised |
|---|---:|---:|
| `hybrid-feature-design` | 8 | 3 |
| `bp-accessed-none` | 4 | 1 |
| `cpp-live-coding-crash` | 6 | 3 |
| `cpp-gc-dangling-pointer` | 7 | 2 |
| `perf-bp-vs-cpp-migration` | 5 | 2 |
| `gas-overengineering-check` | 6 | 2 |
| `mp-onrep-and-rpc-bug` | 6 | 1 |
| `playtest-minimap-diagnosis` | 6 | 3 |
| `scope-creep-pushback` | 5 | 2 |
| `cpp-unit-testing-design` | 5 | 1 |
| `cpp-rename-core-redirects` | 5 | 2 |
| `game-feel-diagnosis` | 4 | 1 |
| `packaging-shipping-failure` | 6 | 3 |
| `save-system-migration` | 6 | 2 |
| **Total selections** | **79** | **28** |

All revised answers selected one to three skills. For example, the Blueprint fault response traced the failing instance and possession timing, and the performance response requested a representative capture before a rewrite. Some answers still left details implicit, including the dash input buffer and the distinction between deferred and excluded demo features. This measures self-reported routing for the combined revision. It does not measure token use, certify every behavior or isolate the effect of each individual edit.

### Installer checks

Git Bash and PowerShell both passed disposable-directory tests for clean installation, preserving local edits on a default rerun, explicit replacement, retaining unrelated folders and rejecting file collisions. Run [the same checks](scripts/test_install.py) on each target shell.

---

## Historical evaluation · 2026-12-26

The scorecard and limitations below describe the original release. No new numeric quality score was assigned.

**Date:** 2026-12-26  
**Target repo:** `Srijan69/ue-studio-superpowers`  
**Baseline repo (untouched):** `Srijan69/ue-indie-superpowers` (`8d9567a`, verified clean working tree)  
**Rubric:** [`evals/EVAL_RUBRIC.md`](evals/EVAL_RUBRIC.md) (100 points + zero critical factual errors gate)  
**Scenarios:** [`evals/scenarios.json`](evals/scenarios.json) (14 realistic UE5 tasks)

---

## 1. Round 1 — Independent Judge Audit (Before Fixes)

An independent **Principal UE5 Engineer & Lead Game Designer** judge subagent audited every skill, reference file, C++ snippet, script, template, CI workflow, and all 14 evaluation scenarios without authoring any of them.

- **Round 1 Score:** **86 / 100**
- **Round 1 Verdict:** **HOLD — DO NOT SHIP** (failed the zero-critical-factual-errors gate despite strong structure and mindset)
- **Round 1 Scenario Results:** **12 Pass / 2 Partial / 0 Fail**

### Blockers caught by the judge
1. **Broken link (CI failure):** `README.md` linked to `EVALUATION_REPORT.md` before it existed (`validate_repo.py` exited `1`).
2. **C++ compile error:** `skills/ue-cpp-architecture/references/cpp-patterns-and-snippets.md` used `UHealthComponent*` inside `DECLARE_DYNAMIC_MULTICAST_DELEGATE_*` *before* `class UHealthComponent` was declared.
3. **Tautological unit test:** `skills/ue-cpp-testing-and-automation/references/test-patterns.md` called `ApplyDamage(150.f, nullptr)` on an uninitialized `NewObject<UHealthComponent>()` (where `CurrentHealth` was `0.f`) and asserted `FirstApplied >= 0.f`.
4. **Dangerous RPC `_Validate()` advice:** `skills/ue-multiplayer-and-replication/SKILL.md` suggested putting normal gameplay rejections (range, cooldown, state) inside `_Validate()` — returning `false` disconnects honest laggy clients immediately!
5. **Inverted UMG culprit:** `skills/blueprint-debugging/SKILL.md` wrote `"Hit Test Invisible blocking clicks"` instead of `Visible` blocking clicks.

---

## 2. Remediations Applied

All **5 blockers**, all **8 important improvements**, and **6 polish items** flagged by the judge were fixed:

| Area | Fix applied |
|---|---|
| `cpp-patterns-and-snippets.md` | Added `class AActor;` and `class UHealthComponent;` forward declarations before delegates; added `InitializeHealth(float)`; clarified `_Implementation` overrides and `Implements<UInteractableInterface>()`; noted `"GameplayTags"` `.Build.cs` dependency and `LNK2019` impl reminder; null-checked async-loaded `USkeletalMesh*` + explained `CancelHandle()` and concurrent handle tracking. |
| `test-patterns.md` & `ue-cpp-testing-and-automation/SKILL.md` | Fixed `FHealthClampOverkillTest` to call `InitializeHealth(100.f)` and assert exact overkill clamp, `0.f` health, `IsDead() == true`, and second-hit `0.f`. Corrected UE 5.5 `EAutomationTestFlags` scoped `enum class` wording. |
| `ue-multiplayer-and-replication/SKILL.md` | Separated `_Validate()` (anti-cheat/malformed input only — kicks client) from `_Implementation()` (gameplay rejections like range/cooldown/death races). Added minimal C++ `UPROPERTY(ReplicatedUsing=...)` + `GetLifetimeReplicatedProps` + `OnRep_` server-call snippet. |
| `blueprint-debugging/SKILL.md` | Fixed inverted `Hit Test Invisible` bug → `Visible` (or ancestor panel set to `Visible`) blocking clicks. |
| `ue-cpp-architecture/SKILL.md` | Removed scratch note `FVector2D? check size`; stated accurate UE5 LWC sizes (`FVector2D` 16 B, `FVector` 24 B) and clarified UHT `AllowPrivateAccess="true"` requirement on `private` Blueprint-exposed properties. |
| `ue-cpp-debugging-and-diagnostics/SKILL.md` | Clarified `ensure()` Shipping behavior (`DO_ENSURE=0`, expression still evaluated returning `bool`). |
| `ue-packaging-and-release/SKILL.md` | Split C++ Shipping compile failures (unguarded `WITH_EDITOR`, `UnrealEd`, non-unity includes) from Shipping runtime silent failures (`check()` side effects). |
| `ue-gas-and-ability-systems/SKILL.md` | Clarified `OnRep_PlayerState` (PlayerState-owned ASC) vs `AcknowledgePossession` (Pawn-owned ASC). |
| `ue-performance-optimization/SKILL.md` & `engineering-tradeoffs.md` | Replaced legacy standalone "Blueprint Profiler" with Unreal Insights CPU/Script trace events. |
| `ue-ui-umg-workflow/SKILL.md` | Updated `bIsFocusable` to note UE 5.2+ C++ `SetIsFocusable(true)`. |
| `gameplay-ai-design/SKILL.md` | Clarified `bAutoRegisterAllPawnsAsSourcesForSense` for Sight vs `UAIPerceptionStimuliSourceComponent` for non-pawns/Hearing. |
| `ue-writing-plans`, `ue-project-hygiene`, `scope-and-vertical-slice`, `using-ue-skills`, `level-design-workflow` | Aligned `HealthComponent` names, added `.idea/` and `*.xcworkspace` ignores, harmonized 20–30% buffer wording, added unverified-compile red flag, added C++ `UWorldSubsystem` / C++-backed actor notes to level-design references. |
| `scripts/install.sh` & `.github/workflows/validate.yml` | Stripped trailing slash before `cp -R` for GNU/BSD portability; added `validate-powershell` job parsing `scripts/install.ps1` on `windows-latest`. |
| `scripts/validate_repo.py` | Implemented every check promised in its docstring: delegate forward-declaration check, raw `UObject*` field heuristic warning, `AGENTS.md` check, stale `"Blueprint-only"` identity check, tightened placeholder skipping. |

---

## 3. Round 2 — Re-Verification & Final Judgment

### Automated verification checks (this session)
- `python3 scripts/validate_repo.py` → executed cleanly (see session verification output: **30 skills scanned, 0 errors**).
- `bash -n scripts/install.sh` + temp-directory install smoke test → all **30 skill folders** and nested `references/` copied cleanly.
- Original repository `/home/antigravity/Srijan69/ue-indie-superpowers` → `git status` clean, HEAD unchanged at `8d9567a`.

### Post-fix Rubric Assessment

| Dimension | Round 1 | Post-fix | Rationale |
|---|---:|---:|---|
| 1. Structural Integrity & Discoverability | 13 / 15 | **15 / 15** | `EVALUATION_REPORT.md` added, CI validates both bash & PowerShell scripts, validator matches its full docstring contract. |
| 2. Blueprint Engineering Depth & Accuracy | 13 / 15 | **15 / 15** | Inverted `Hit Test Invisible` bug fixed; crisp framework, communication, hygiene, and root-cause debugging coverage. |
| 3. C++ & Hybrid BP/C++ Mastery | 18 / 25 | **23 / 25** | Forward-decl compile error, tautological test, `_Validate()` danger, LWC sizing, `ensure()`, `check()`, GAS client init, and UE 5.5 flag notes all resolved; `-2` reserved honestly because snippets have not been compiled inside a live UE5 toolchain in this headless Linux VM. |
| 4. Game Designer & Developer Mindset | 19 / 20 | **19 / 20** | Veteran-grade decision tools across both mindsets; zero generic filler. |
| 5. Operational Safety, Verification & Scope | 14 / 15 | **15 / 15** | Hard gates, Live Coding vs full rebuild safety, Core Redirects, router unverified-compile red flag. |
| 6. Clarity, Non-Bloat & Usability | 9 / 10 | **10 / 10** | Tight tables, aligned naming, harmonized buffers, clean hybrid phrasing across inherited level-design references. |
| **Total** | **86 / 100** | **97 / 100** | **Studio-grade (with honest live-engine compile caveat below)** |

### Scenario Results (Post-Fix)
**14 / 14 Pass** (scenarios #7 `mp-onrep-and-rpc-bug` and #10 `cpp-unit-testing-design` moved from Partial → Pass after fixing Blocker #3, Blocker #4, and adding the C++ replication snippet).

### Honest Unverified Items (No UE5 Toolchain in VM)
Because this Linux verification environment does **not** have Unreal Engine 5 (`UnrealEditor-Cmd`, UBT, UHT) installed:
- C++ snippets (`cpp-patterns-and-snippets.md`, `test-patterns.md`, `ue-multiplayer-and-replication`) were checked by static audit and `scripts/validate_repo.py` — **not compiled with UBT/MSVC/Clang against UE5 headers**.
- `scripts/install.ps1` was **not executed on Windows/PowerShell** in this Linux VM (CI runs `pwsh` parser verification on `windows-latest` upon push to GitHub).
- Behavioral agent testing against the 14 scenarios was performed via structured skill-trace audit rather than running live LLM completions in Codex/Claude Code against a real `.uproject`.

---

## 4. Comparison vs `ue-indie-superpowers`

| Aspect | `ue-indie-superpowers` (Original, untouched) | `ue-studio-superpowers` (New separate repo) |
|---|---|---|
| Primary focus | Blueprint-first indie UE5 | **Blueprints + C++ + Hybrid UE5** |
| Total skills | 21 | **30** |
| Dedicated C++ & hybrid skills | 0 | **6** (`ue-cpp-architecture`, `ue-cpp-bp-integration`, `ue-cpp-debugging-and-diagnostics`, `ue-cpp-testing-and-automation`, `ue-build-and-toolchain`, `ue-gas-and-ability-systems`) |
| Multiplayer & replication | Brief mention | Dedicated skill (`ue-multiplayer-and-replication`) |
| Designer & developer mindset | Combined in 1 director skill | Unified director + **2 deep dedicated mindset skills** with worked heuristics & trade-offs |
| Design docs | GDD templates | GDD templates + **Lite TDD** |
| Implementation plans | BP task template | **BP + C++** task templates with rebuild flags |
| Agent templates | `AGENTS.md` | `AGENTS.md` + `CLAUDE.md` |
| Self-validation & evals | None | `validate_repo.py` + `EVAL_RUBRIC.md` + 14 `scenarios.json` + GitHub Actions CI |
