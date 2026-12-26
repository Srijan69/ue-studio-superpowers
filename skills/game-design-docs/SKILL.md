---
name: game-design-docs
description: Use when writing, formalizing, or reviewing game design documents or lightweight technical design docs (TDDs), including pitches, mechanic specs, system specs, level briefs, enemy specs, encounter specs, and BP/C++ architecture specs.
---

# Game Design Docs (GDD & Lite TDD)

Good design docs are short, concrete, and testable. If a designer can't tell when it's fun — and an engineer can't tell how to test it — the doc isn't finished.

## Rules

- **One page beats ten.** Link, don't duplicate.
- **Emotion → rule → test.** Every feature states what the player feels, the observable rule, and how to verify it.
- **Every number has a starting value** marked as a tuning knob (never "fast", "a bit", "balanced").
- **Zero `TBD` / `etc.` / `as appropriate`.** Decide now or put it in an explicit **Open Questions** section with an owner.
- **Always include a cut-down version** for when schedule pressure hits.
- Save to `Docs/designs/` and update when the design changes.

## Templates

### Pitch (one page)
Title · one-sentence hook · 3 trade-off design pillars (*"we value A over B, so no C"*) · target player · core loop (verb → challenge → reward → growth) · key mechanics · progression · platform, mode (SP/MP), team, timeline · BP/C++/Data strategy · reference games & key difference · top 3 risks · minimum shippable version.

### Mechanic spec
Purpose (feeling & dynamic served) · player-facing rules · inputs (Enhanced Input actions) · feedback (anticipation, action, impact, reaction, recovery) · tuning knobs with starting values · edge cases & fail states · interactions with other systems · data container · test steps in PIE · cut-down version.

### System spec (combat, economy, inventory, progression, crafting)
Inputs/outputs · single source of truth · data model (`UPrimaryDataAsset` / `DataTable` / `CurveTable` / `GameplayTags`) · formulas with worked examples · balance levers · degenerate loop / exploit risks · UI & save-data needs · dependencies.

### Technical Design Doc (TDD — lite, for C++/hybrid or complex systems)
Problem & constraints · invariants & ownership lifecycle · **BP vs C++ vs Data split** (and why) · classes/components/subsystems/interfaces (with module path) · replication/authority model (if multiplayer) · memory/GC/perf considerations · failure modes & safe fallbacks · Core Redirect / save migration impact · **testing strategy** (Automation tests + PIE + Net PIE) · rollback/cut-down option.

### Level brief
Purpose (learn / feel / do) · target duration · entry & exit state · mechanics taught/tested · critical path · encounters · secrets · pacing curve · metrics · art/audio mood · playtest questions. (For full LDD, use `level-design-workflow`.)

### Enemy / NPC spec
Combat role (what it makes the player do) · silhouette & readability · behaviours (idle, notice, engage, attack, recover, reposition) · telegraphs (windup / active / recovery in seconds) · stats & tuning Data Asset · weaknesses & counterplay · aggro token cost · spawn rules · AI approach (FSM / BT+EQS / StateTree).

### Encounter spec
Space layout & sightlines · enemy mix & wave/spawn timing · player tools & cover · win/fail conditions · checkpoint placement · target duration & difficulty · expected failure reason (teaches what?).

## Self-review before finalizing
- No placeholders or vague adjectives?
- Pillars sharpened (not generic)?
- Every rule observable and testable?
- Single source of truth and BP/C++/Data split clear (when technical)?
- Scope realistic and cut-down version defined?
