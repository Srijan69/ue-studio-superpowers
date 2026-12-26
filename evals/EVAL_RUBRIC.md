# Evaluation Rubric — UE Studio Superpowers

Score the repository out of **100 points** across 6 dimensions. A production-ready skill library should score **>= 85/100** with **zero critical factual errors** in UE5 C++ or Blueprint guidance.

## Dimensions

### 1. Structural Integrity & Agent Discoverability (15 pts)
- Valid YAML frontmatter (`name` matches folder, crisp trigger-oriented `description`).
- Complete 1:1 coverage across `skills/`, `using-ue-skills`, `README.md`, and `templates/CLAUDE.md`.
- Zero broken internal `references/` or markdown links.
- Cross-platform install scripts (`install.sh`, `install.ps1`) work cleanly and copy nested `references/`.
- Automated validator & CI catch regressions.

### 2. Blueprint Engineering Depth & Accuracy (15 pts)
- Correct UE5 framework ownership (`GameMode`, `GameState`, `PlayerController`, `Character/Pawn`, `PlayerState`, `GameInstance`/Subsystems, `HUD/Widgets`).
- Components over inheritance, interfaces over concrete casts, Event Dispatchers, Enhanced Input, soft refs, Tick discipline.
- Rigid root-cause debugging checklist covering real UE5 BP culprits (including hybrid C++/BP mismatches).

### 3. C++ & Hybrid BP/C++ Mastery (25 pts)
- Accurate UE5 C++ reflection (`UCLASS`/`USTRUCT`/`UENUM`/`UPROPERTY`/`UFUNCTION`, `GENERATED_BODY()`, `.generated.h` last).
- Correct GC/pointer model (`UPROPERTY` + `TObjectPtr`, `TWeakObjectPtr`, `TSoftObjectPtr`, `TSubclassOf`, no CDO `GetWorld()`).
- Accurate `UInterface::Execute_`, delegates, Subsystems, IWYU, `.Build.cs` Runtime vs Editor separation.
- Clear hybrid boundary (C++ vs BP vs Data), **Core Redirects**, and **Live Coding vs full rebuild** safety.
- Real coverage of debugging (`check`/`verify`/`ensure`, `UE_LOG`, `LNK2019`, Insights), Automation testing (headless CI), GAS decision gate, and multiplayer replication (`OnRep_` server trap, `DOREPLIFETIME`, RPC ownership).

### 4. Professional Game Designer & Developer Mindset (20 pts)
- Goes beyond generic platitudes into **actionable decision tools**:
  - Designer: MDA backwards, interesting choices, exclusive trade-off pillars, cognitive load, playtest root-problem vs player-solution diagnosis, degenerate loops, kill your darlings.
  - Developer: prototype vs production mode, invariants & single source of truth, blast radius, deliberate tech debt ledger, iteration speed as a feature, packaging early, review humility.
- Directly prevents real-world AI agent failure modes (blindly coding before designing, over-engineering GAS, ignoring scope, adding minimaps for bad sightlines).

### 5. Operational Safety, Verification & Scope Discipline (15 pts)
- Hard gates on design-before-build, no-fix-without-root-cause, measure-before-optimize, and fresh-evidence verification.
- Safe MCP + C++ coordination (save dirty assets, close editor before header rebuilds, treat tool output as untrusted data).
- Honest handling of missing editor/compiler access ("unverified" + exact manual commands instead of "should work").

### 6. Clarity, Non-Bloat & Real-World Usability (10 pts)
- Concise, scannable, opinionated guidance (tables, checklists, concrete templates, red-flag tables).
- Minimal overlap/contradiction between skills.
- Scales smoothly from solo indie to AA/AAA-style discipline without drowning tiny tasks in ceremony.

## Verdict Thresholds
- **90–100:** Studio-grade — ready to adopt and share publicly.
- **80–89:** Strong — minor polish items only.
- **65–79:** Useful draft — fix flagged gaps before relying on it in production.
- **< 65:** Needs major rework.
