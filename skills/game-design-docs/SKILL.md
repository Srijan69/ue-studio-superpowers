---
name: game-design-docs
description: Use for writing or reviewing a pitch, game spec, level brief or technical design. Skip informal ideation.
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

Open only the template for the requested document.

- [Pitch (one page)](references/pitch.md)
- [Mechanic spec](references/mechanic.md)
- [System spec (combat, economy, inventory, progression, crafting)](references/system.md)
- [Technical Design Doc (TDD — lite, for C++/hybrid or complex systems)](references/technical-design.md)
- [Level brief](references/level.md)
- [Enemy / NPC spec](references/enemy.md)
- [Encounter spec](references/encounter.md)

## Self-review before finalizing
- No placeholders or vague adjectives?
- Pillars sharpened (not generic)?
- Every rule observable and testable?
- Single source of truth and BP/C++/Data split clear (when technical)?
- Scope realistic and cut-down version defined?
