# UE Studio Superpowers 🎮⚡

**30 modular skills that teach AI coding agents (Codex, Claude Code, and any `SKILL.md`-compatible agent) to work like a veteran Unreal Engine 5 game designer and developer — fluent in both Blueprints and C++.**

Instead of jumping straight into spaghetti graphs, brittle C++, or bloated features, your agent brings **real studio habits**:
- **Professional Game Designer mindset:** design emotions before rules, enforce sharp pillars, manage cognitive load, diagnose root player problems instead of blindly implementing tester suggestions, and cut darlings ruthlessly.
- **Professional Game Developer mindset:** know prototype vs production mode, defend invariants and ownership, respect compile/iteration speed, track technical debt honestly, and choose the right layer (**C++ vs Blueprint vs Data**).
- **Full UE5 Craft:** Blueprints, modern UE5 C++, hybrid BP/C++ integration, Live Coding safety, Core Redirects, Automation Testing, GAS, Multiplayer/Replication, Level Design, AI, UI/UMG, Data/Save migration, Profiling, and Packaging.

> Built as a separate, expanded sibling inspired by [ue-indie-superpowers](https://github.com/Srijan69/ue-indie-superpowers). The original repository remains completely untouched and focused on Blueprint-first indie workflows; this repository covers **Blueprints + C++ + hybrid workflows + deeper pro designer/developer mindset + automated validation & evaluation rubrics**.

---

## Who is this for? 👥

- **Solo devs & small indie teams** using Blueprints, C++, or both in UE5.
- **Hybrid UE5 teams** that want clean, stable seams between C++ foundations, Blueprint orchestration, and Data Assets.
- **Developers using Unreal MCP servers** alongside an IDE (Rider / Visual Studio / VS Code) who want disciplined editor + source-code coordination.
- **Anyone who wants their AI agent to think about *fun, architecture, and shipping*** — not just emit snippets.

---

## Quick Start 🚀

### 1. Clone the repo

```bash
git clone https://github.com/Srijan69/ue-studio-superpowers.git
cd ue-studio-superpowers
```

### 2. Install the skills

**macOS / Linux**
```bash
bash scripts/install.sh
```

**Windows (PowerShell)**
```powershell
.\scripts\install.ps1
```

**Custom directory (e.g. Claude Code or project-local)**
```bash
bash scripts/install.sh ~/.claude/skills
# or project-local:
bash scripts/install.sh /path/to/MyGame/.codex/skills
```

### 3. Add project instructions

Copy [`templates/AGENTS.md`](templates/AGENTS.md) (Codex / AGENTS-compatible) or [`templates/CLAUDE.md`](templates/CLAUDE.md) (Claude Code) into the root of your Unreal project.

### 4. Test it

Ask your agent inside your UE5 project:
> "I want to add a stamina-based dash and parry mechanic to my action game. How should we design and split it between C++, Blueprints, and Data?"

If it checks `using-ue-skills`, asks focused design/scope questions, proposes a clear BP/C++/Data split, and refuses to create files until you approve the design — it's working.

---

## The 30 Skills 📚

### Mindset & Direction (3)
| Skill | What it does |
|---|---|
| `ue-pro-game-dev` | Director skill unifying pro game design, BP+C++ UE5 engineering, operating loop, and definition of done |
| `game-designer-mindset` | MDA backwards, meaningful choices, sharp pillars, cognitive load, playtest root-cause diagnosis, killing darlings |
| `game-developer-mindset` | Prototype vs production mode, invariants, blast radius, tech debt ledger, iteration speed, code review humility |

### Process & Entry (8)
| Skill | What it does |
|---|---|
| `using-ue-skills` | Master router with workflow order, BP/C++/Data rule, and red-flag table |
| `game-brainstorming` | Hard gate: design + BP/C++ split approved before any code or asset is created |
| `scope-and-vertical-slice` | True cost check (BP, C++, UI, audio, VFX, MP, QA), MoSCoW, vertical slice, cut lists |
| `game-design-docs` | Crisp GDD templates (Pitch, Mechanic, System, Level, Enemy, Encounter) + **Lite TDD** |
| `ue-writing-plans` | Small-step plans with separate **Blueprint** and **C++** task templates & rebuild flags |
| `ue-executing-plans` | Batched execution across UBT builds and MCP editor edits with checkpoints |
| `ue-mcp-workflow` | Safe live-editor MCP rules + coordinating editor asset saves with C++ header rebuilds |
| `ue-verification-and-playtesting` | Fresh-evidence iron law across UBT, BP compile, Automation tests, PIE, Net PIE, and playtests |

### Blueprint Craft (2)
| Skill | What it does |
|---|---|
| `blueprint-architecture` | Framework ownership, components, interfaces, dispatchers, Enhanced Input, hygiene, C++ promotion |
| `blueprint-debugging` | Rigid root-cause workflow for Accessed None, Casts, input, overlaps, timing, AI, UI, and hybrid mismatches |

### C++ & Hybrid Engineering (6)
| Skill | What it does |
|---|---|
| `ue-cpp-architecture` | Reflection macros, `TObjectPtr`/`TWeakObjectPtr`/`TSoftObjectPtr`, GC safety, Subsystems, `UInterface`, delegates, IWYU |
| `ue-cpp-bp-integration` | Hybrid C++/BP seam, `BlueprintNativeEvent`, designer metadata, **Core Redirects**, Live Coding boundary |
| `ue-cpp-debugging-and-diagnostics` | Crash callstacks, `check`/`verify`/`ensure`, `UE_LOG`, Unreal Insights, GC leaks, UHT/UBT/`LNK2019` |
| `ue-cpp-testing-and-automation` | Unit/integration Automation tests, pure logic extraction, Data Validation, headless `UnrealEditor-Cmd` CI |
| `ue-build-and-toolchain` | Live Coding vs full rebuild table, `.Build.cs` Runtime vs Editor deps, plugins vs modules, UBT/UAT CLI |
| `ue-gas-and-ability-systems` | Honest GAS adopt-vs-skip gate, ASC placement, AttributeSets, GEs, Cues, replication modes, prediction |

### Gameplay Systems & Craft (6)
| Skill | What it does |
|---|---|
| `ue-multiplayer-and-replication` | Server authority, `DOREPLIFETIME`, C++ `OnRep_` trap, RPC ownership, relevancy, Net PIE emulation |
| `level-design-workflow` | Studio-grade level pipeline (brief → paper → metrics → whitebox → lock → art → ship) + 5 reference guides |
| `game-feel-and-juice` | Responsiveness first, 5-stage action feedback, tuning baselines, BP & C++ implementation notes |
| `gameplay-ai-design` | Combat roles, telegraphs, aggro tokens, FSM vs BT+EQS vs StateTree, hybrid C++/BP AI split |
| `ue-ui-umg-workflow` | Event-driven UMG/Common UI, `BindWidget` hybrid pattern, gamepad focus, scaling, `FText`, accessibility |
| `ue-data-and-save-systems` | Data Assets/Tables/Curves/Tags, soft refs & async loading, `IsDataValid`, versioned `USaveGame` migration |

### Delivery, Quality & Production (5)
| Skill | What it does |
|---|---|
| `ue-performance-optimization` | Measure-first iron law, Unreal Insights, BP-vs-C++ profiling, draw calls, GPU, memory, GC/PSO hitches |
| `ue-project-hygiene` | Asset + C++ naming, `Source/` & `Content/` layout, Git LFS/Perforce binary rules, redirectors, cleanup |
| `game-production-planning` | Milestones, weekly playable outcomes, 2x–5x estimation, buffers, cut lists, risk register |
| `ue-review-checklist` | Severity-ranked audits across Design, BP, C++, Boundary, MP, Data, Tests, Levels, UI, Perf, Hygiene |
| `ue-packaging-and-release` | Dev/Test/Shipping builds, cook coverage, C++ Shipping hygiene, symbols, PSO caching, store checklists |

---

## Validation & Evaluation Harness 🧪

This repository validates and evaluates itself rather than relying on vibes:

```bash
# Structural, frontmatter, link, routing, README, and C++ snippet sanity checks
python3 scripts/validate_repo.py

# Syntax-check and dry-test the installer
bash -n scripts/install.sh
bash scripts/install.sh /tmp/test-ue-skills
```

- [`evals/EVAL_RUBRIC.md`](evals/EVAL_RUBRIC.md) — 100-point rubric for judging skill quality, UE5 accuracy, mindset depth, and agent safety.
- [`evals/scenarios.json`](evals/scenarios.json) — 14 realistic UE5 evaluation scenarios (BP, C++, hybrid, multiplayer, GAS, testing, performance, scope pushback, playtest misdiagnosis, Live Coding traps).
- [`EVALUATION_REPORT.md`](EVALUATION_REPORT.md) — Independent judge critique, issues found & fixed, verification log, and final scorecard.

---

## License & Attribution 📄

MIT License — see [LICENSE](LICENSE).

Derived in part from [ue-indie-superpowers](https://github.com/Srijan69/ue-indie-superpowers) (MIT, Copyright © 2026 Sai), including the `level-design-workflow` skill and its five reference guides. Expanded with C++ engineering, hybrid BP/C++ integration, multiplayer, GAS, automation testing, dedicated designer/developer mindset skills, automated validation, and evaluation rubrics.
