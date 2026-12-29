---
name: using-ue-skills
description: Use for selecting UE5 skills when routing is unclear. Skip simple questions and tiny fixes.
---

# Using the UE Studio Skills

Choose one primary skill for the current task and at most two helpers for concrete gaps. Simple questions and tiny fixes can skip routing and planning.

The router is an index. Pick the row that matches the outcome the user needs now. Revisit the table when that outcome changes. A linked skill is optional context, never a chain to load in full. Respect the user's scope, project conventions and existing approvals. Always verify changes and protect unsaved work, even on the short path.

## Routing table

### Mindset & big picture
| Situation | Skill |
|---|---|
| Coordinating a playable slice across design, engineering and production | `ue-pro-game-dev` |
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

Respect the existing project type and check version-sensitive APIs against the installed engine.

## Examples

- A missing Blueprint reference starts with `blueprint-debugging`. Add `ue-mcp-workflow` if inspecting the live graph.
- A new hybrid mechanic starts with `game-brainstorming`. For trade-offs add `game-designer-mindset` and `ue-cpp-bp-integration` only if needed.
- A crash after a reflected field edit starts with `ue-cpp-debugging-and-diagnostics`. Check rebuild safety in `ue-build-and-toolchain`.
- A request to rewrite slow gameplay starts with `ue-performance-optimization`. Profile first, change the measured bottleneck, then repeat the capture.
