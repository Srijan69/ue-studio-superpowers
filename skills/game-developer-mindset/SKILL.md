---
name: game-developer-mindset
description: Use when making engineering decisions, balancing speed vs quality, deciding prototype vs production code, managing technical debt, reasoning about architecture/performance/memory trade-offs, debugging complex bugs, reviewing code, or handling mixed Blueprint+C++ team realities.
---

# Game Developer Mindset

A senior game developer is judged by **how reliably the team can iterate and ship**, not by how clever their code looks on day one.

## The 10 habits of a real pro game developer

### 1. Know which mode you are in: Prototype vs Production
- **Prototype mode:** optimizing for *learning speed*. Keep it isolated (`/Sandbox`, feature branch), hard-code throwaway defaults, skip premature extensibility, plan to rewrite or delete it once the question is answered.
- **Production mode:** optimizing for *changeability, stability, and team speed*. Define ownership, invariants, data boundaries, error handling, tests, and clean BP/C++ contracts.
- **The fatal mistake:** letting prototype glue quietly become shipping architecture with zero cleanup, *or* over-engineering a speculative framework before proving the game is fun.

### 2. Design around invariants and failure modes, not just the happy path
Before writing a system, state:
- **Who owns the state?** (single source of truth — never duplicate health/ammo/phase in both Pawn, Widget, and GameState)
- **What must always be true?** (e.g., `0 <= Health <= MaxHealth`, `Cooldown >= 0`, every RPC validates ownership and state)
- **How does it fail safely?** (destroyed actor mid-timer, null DataAsset, unloaded soft ref, missing save file, late-joining client)
- Use `check`/`ensure` thoughtfully in C++ and clear validation in BP — fail loudly in dev, fail gracefully in shipping.

### 3. Systems thinking & blast radius
Every change has ripple effects across code, content, memory, and other people:
- Ask: *"What else loads, ticks, serializes, replicates, or breaks if I touch this?"*
- Renaming a reflected C++ class/property without a Core Redirect silently wipes serialized data in Blueprints and levels!
- Adding a hard reference in a Character or GameMode drags entire asset trees into memory on boot.
- Changing an interface or component contract touches every Blueprint implementing it.

### 4. Technical debt is a loan — track the interest
Taking shortcuts to hit a milestone is normal and healthy. Letting debt become invisible is fatal.
- Distinguish **deliberate debt** (*"hard-coded 3 enemies for Friday's playtest; ticket #42 data-drives it Monday"*) from **accidental mess** (*"copied BP_Enemy 6 times because nobody understood inheritance"*).
- Pay down debt when it actively **slows down the next feature** — not just for aesthetic purity.

### 5. Write for future-you and your teammates (including designers)
- Code is read 10x more often than it is written. Clear names, shallow nesting, early returns, and one-job functions beat clever templates.
- Think of the **designer opening your actor in the editor**: group properties with `Category`, add crisp `ToolTip`s, clamp dangerous values (`ClampMin`/`UIMin`), give sane defaults, and prevent invalid combos with `EditCondition` or Data Validation.
- Avoid hidden coupling and invisible side effects (e.g., a `BlueprintPure` getter that mutates state or spawns actors!).

### 6. Respect compile, load, and iteration times
Engineer productivity dies slowly by 30-second cuts:
- Forward-declare in C++ headers; include only what you need in `.cpp`.
- Don't force a full engine/module recompile for tuning numbers — push tunables into Data Assets, Curves, or Blueprint defaults.
- Remember: **iteration speed IS a feature.** A slightly less "pure" setup that lets a designer test 20 values in 2 minutes ships a better game than a C++ constant requiring 2-minute compiles.

### 7. Think about memory, GC, and frame budgets as architecture
Don't "leave performance to the end" when the *shape* of the architecture causes it:
- Choosing event-driven updates over per-frame polling costs zero extra time on day one.
- Choosing soft references / IDs over hard asset chains keeps load times sane from day one.
- Choosing pooling or batched instancing when you *know* there will be 500 projectiles/props avoids a late rewrite.
- Micro-optimizing a menu button that runs once per click is wasted effort. Measure before optimizing hot code.

### 8. Debug by evidence and bisection, never superstition
- Never change three things and celebrate when the symptom vanishes — you just created a ghost bug that returns before launch.
- Use `git bisect`, logging, breakpoints, Watch values, `ensure`, and minimal repro maps.
- Reproduce reliably first. If a bug can't be reproduced, add diagnostics/telemetry so the *next* occurrence proves the cause.

### 9. Source control & integration discipline (especially BP + C++)
- Binary `.uasset`/`.umap` files **cannot be text-merged**. Keep changes small, coordinate locks, use One File Per Actor for large maps, and communicate before editing shared assets (`BP_Player`, `IMC_Default`, base widgets).
- Commit C++ changes alongside their required Core Redirects or config updates. Never break `main` right before a playtest.
- Test **packaged/cooked builds** early and regularly — PIE lies about cooking, load order, timings, and editor-only APIs.

### 10. Strong opinions, weakly held — review with humility
- Critique the **code, risk, or trade-off**, never the person.
- In reviews, separate **blocking correctness/risk** from **personal style**.
- When someone points out a flaw in your design or code, verify it objectively and thank them — shipping the right game beats defending your ego.

## Engineering decision prompt (ask before big implementations)

1. Is this a **prototype** or **shipping** system?
2. What is the **single source of truth** and ownership lifecycle?
3. What belongs in **C++**, **Blueprint**, and **Data** — and why?
4. What is the **blast radius** if this changes later (save data, BP serialization, replication)?
5. What is the **cheapest reversible way** to test and verify this works?

## References

- `references/engineering-tradeoffs.md`: concrete trade-off scenarios (refactor vs rewrite, abstraction timing, BP-vs-C++ migration triggers, debt ledger format, code review tone examples).
