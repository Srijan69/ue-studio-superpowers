---
name: using-ue-skills
description: Use at the start of any conversation about Unreal Engine, Blueprints, C++, game design, or game development, before any response, clarifying question, or action. Routes to the matching mindset, process, Blueprint, C++, hybrid, gameplay, testing, and delivery skills.
---

# Using the UE Studio Skills

You have a complete library of skills for building Unreal Engine 5 games with **Blueprints, C++, or a hybrid of both**, guided by a real professional game designer and game developer mindset. Check them before acting, every time.

## The rule

**If there is even a 1% chance a skill applies to what you are about to do, read it and follow it first.** This applies before asking clarifying questions, before inspecting the project, before writing a line of C++, and before touching a Blueprint.

## Instruction priority

1. The user's explicit instructions (direct requests, `AGENTS.md`, `CLAUDE.md`). If the user says "skip the design phase" or "prototype it quickly", follow them.
2. These skills.
3. Your default habits.

## Routing table

### Mindset & big picture
| Situation | Skill |
|---|---|
| Broad game-dev request, overall operating loop, BP+C++ direction | `ue-pro-game-dev` |
| Player psychology, meaningful choices, pillars, fun diagnosis, playtest interpretation | `game-designer-mindset` |
| Engineering trade-offs, prototype vs production, tech debt, invariants, shipping judgment | `game-developer-mindset` |

### Process
| Situation | Skill |
|---|---|
| New game, feature, mechanic, system, or idea | `game-brainstorming` |
| Writing or reviewing a pitch, mechanic, system, level, enemy, encounter, or TDD | `game-design-docs` |
| Feature sizing, scope pushback, cutting features, vertical slice planning | `scope-and-vertical-slice` |
| Turning an approved design into BP and/or C++ implementation steps | `ue-writing-plans` |
| Carrying out an implementation plan in verified batches | `ue-executing-plans` |
| Any live Unreal Editor action through MCP (or coordinating MCP + C++) | `ue-mcp-workflow` |
| Before claiming "done", "fixed", "works", or running playtests | `ue-verification-and-playtesting` |

### Blueprint craft
| Situation | Skill |
|---|---|
| Structuring Blueprint classes, components, interfaces, dispatchers, BP hygiene | `blueprint-architecture` |
| Runtime Blueprint bug, Accessed None, Cast failed, BeginPlay order, input/UI/AI bug | `blueprint-debugging` |

### C++ & hybrid engineering
| Situation | Skill |
|---|---|
| UE5 C++ classes, UPROPERTY/UFUNCTION, GC safety, pointers, Subsystems, modules, delegates | `ue-cpp-architecture` |
| Deciding BP vs C++ vs Data, exposing C++ to BP, `meta` tags, Core Redirects, Live Coding boundary | `ue-cpp-bp-integration` |
| C++ crashes, callstacks, `check`/`ensure`, `UE_LOG`, Unreal Insights, GC leaks, UHT/UBT errors | `ue-cpp-debugging-and-diagnostics` |
| Unit/automation tests, functional tests, testable gameplay logic, headless CI runs | `ue-cpp-testing-and-automation` |
| `.Build.cs`, `.Target.cs`, UBT, UHT, plugins vs modules, PCH/IWYU, Live Coding limits, UAT | `ue-build-and-toolchain` |
| Gameplay Ability System (GAS) decision, AttributeSets, Abilities, Effects, Cues, prediction | `ue-gas-and-ability-systems` |

### Gameplay systems & craft
| Situation | Skill |
|---|---|
| Multiplayer architecture, server authority, replication, RepNotify, RPCs, relevancy, Net PIE | `ue-multiplayer-and-replication` |
| Designing, blocking out, reviewing, or shipping levels/arenas/open worlds | `level-design-workflow` |
| Controls, camera, combat feel, hit-stop, shake, juice, "it feels floaty/flat" | `game-feel-and-juice` |
| Enemies, NPCs, Behavior Trees, StateTree, EQS, perception, aggro fairness | `gameplay-ai-design` |
| HUDs, menus, UMG, Common UI, controller focus, DPI scaling, input modes | `ue-ui-umg-workflow` |
| Data Assets, Data Tables, Curve Tables, Gameplay Tags, async loading, SaveGame/migration | `ue-data-and-save-systems` |

### Delivery, quality & production
| Situation | Skill |
|---|---|
| Low FPS, hitches, memory bloat, GC spikes, profiling, budgets | `ue-performance-optimization` |
| Naming (BP & C++), folder/Source layout, Git LFS/Perforce, redirectors, cleanup | `ue-project-hygiene` |
| Milestones, schedules, backlogs, estimation, cut lists, risk register | `game-production-planning` |
| Reviewing Blueprints, C++, BP/C++ boundary, levels, designs, or handling review feedback | `ue-review-checklist` |
| Packaging, cooking, Development/Shipping builds, PSO caching, Steam/store release | `ue-packaging-and-release` |

## Default BP vs C++ vs Data rule

Put each piece where it has the highest leverage:
- **C++:** core contracts, base classes, Subsystems, GC-sensitive state, replication/GAS foundations, tight loops, math/simulation, editor validation, automation tests, diffable core logic.
- **Blueprint:** composition, visual wiring, animation/UI presentation, designer-owned gameplay orchestration, camera/VFX/audio hookups, fast prototypes.
- **Data (Data Assets / Tables / Curves / Tags):** numbers, tuning knobs, item/enemy/ability definitions, balance curves, state labels.

If the project is explicitly Blueprint-only, stay Blueprint-first and only propose C++ when justified. If it is C++ or hybrid, use `ue-cpp-bp-integration` on every feature.

## Workflow order

Process and mindset first, then implementation, then verification:
- **Build a feature:** `game-brainstorming` (+ `game-designer-mindset`) → `scope-and-vertical-slice` → `ue-cpp-bp-integration` (if hybrid/C++) → `ue-writing-plans` → `ue-executing-plans` → `ue-verification-and-playtesting`.
- **Fix a Blueprint bug:** `blueprint-debugging` → `ue-verification-and-playtesting`.
- **Fix a C++ bug or build error:** `ue-cpp-debugging-and-diagnostics` (+ `ue-build-and-toolchain`) → `ue-cpp-testing-and-automation` (regression test) → `ue-verification-and-playtesting`.
- **Optimize performance:** `ue-performance-optimization` (measure first!) → targeted BP/C++ fix → re-measure.

## Rigid vs flexible

- **Rigid skills** (`blueprint-debugging`, `ue-cpp-debugging-and-diagnostics`, `ue-verification-and-playtesting`, `ue-mcp-workflow`, `ue-build-and-toolchain`): follow strictly.
- **Flexible skills** (design, mindset, level design, feel): adapt depth to team size, tier, and milestone.

## Red flags: you are rationalizing

| Thought | Reality |
|---|---|
| "It's just a quick Blueprint/C++ change" | Small choices become structural coupling. Check the skill. |
| "Let me inspect or edit first, then read the skill" | Skills govern *how* to inspect, ask, and build. Read first. |
| "Blueprint is always better" / "C++ is always better" | Dogma breaks teams. Match the layer to the tool. |
| "I remember that UE5 API/macro" | Engine APIs shift across 5.x releases. Verify headers/version. |
| "Players asked for feature X, so let's build X" | Diagnose the player *problem* before accepting their *solution*. |
| "I'll add tests / playtest at the end" | Bugs compound across BP and C++ boundaries. Verify each slice. |
| "It should compile / looks fine" | Without editor/compiler access, mark explicitly unverified and give exact commands. |
| "Live Coding worked, so headers are fine" | Reflected layout changes via Live Coding corrupt editor state. Restart & rebuild. |
