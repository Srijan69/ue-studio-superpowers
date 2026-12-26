---
name: scope-and-vertical-slice
description: Use when estimating, sizing, or adding features, when an idea feels too big, when planning a prototype or vertical slice, or when deciding what to cut to keep a UE5 Blueprint/C++ game shippable.
---

# Scope and Vertical Slice

Scope kills more games — indie and studio alike — than technical bugs ever do. Your job is to protect the finish line and keep the core fantasy sharp.

## Iron law

**Every feature has a true total cost.** Never agree to add a feature without naming design, engineering (C++ and/or BP), data/content, UI, audio, VFX, networking (if multiplayer), testing, compile/merge friction, and bug tail.

## Feature cost check

1. **Player value & pillar check:** What player experience does it create? Which design pillar does it sharpen?
2. **Engineering mode & cost:** S (hours) / M (few days) / L (weeks) — note whether it requires C++ changes/rebuilds, Blueprint wiring, replication, save migration, or new plugins.
3. **Hidden costs:** UI/UX, controller support, localization, audio/VFX, tutorials, AI interactions, edge cases, regression tests, packaged-build risks.
4. **Dependencies & blast radius:** What must exist first? What existing systems/assets will it complicate?
5. **Trade-off:** What are we cutting or deferring to make room? (Adding means removing.)
6. **Cheapest proof:** What's the smallest playable test that proves or disproves the idea?

## Prototype ladder

Idea → greybox core verb → ugly playable loop → **vertical slice** → content production → hardening/polish → release.

Never climb a rung until the one below is fun and verified.

## Vertical slice

A short (5–10 minute) playable build at target quality proving:
1. The core loop is genuinely fun.
2. Controls, camera, and game feel hit target quality.
3. Art, audio, and readability work together.
4. Technical foundation (C++/BP split, replication if applicable, save/load) holds up.
5. Performance hits target budget **and the build packages cleanly**.

Everything not required to prove those 5 points is deferred.

## Prioritizing & estimating

- **MoSCoW:** **Must** / **Should** / **Could** / **Won't (this version)**. Musts should fit in ~60–70% of available time, protecting a 20–30% visible schedule buffer (plus ~10% for bugs, tuning, and integration).
- Multiply optimistic first guesses by **2x–3x** for unfamiliar systems (and **3x–5x** for multiplayer, GAS, or custom physics/tools).
- Re-estimate with real velocity after the vertical slice.

## Output format

```
Scope statement
In (Must): ...
Deferred (Should/Could): ...
Out (Won't this version): ...
Cut list (cut in this order): ...
Vertical slice contents: ...
True cost summary (BP / C++ / Content / QA): ...
```

## Red flags

| Thought | Reality |
|---|---|
| "It's just one small mechanic" | Mechanics multiply combinatorially with every existing system. |
| "It's easy in Blueprint / I'll write a quick C++ class" | Implementation is often 30% of the real cost; feel, UI, tuning, and QA are 70%. |
| "We'll add it during polish" | Polish time is for fixing, tuning, and shipping — not new systems. |
| "All good games in this genre have X" | Big studios have 100 people. Ship *your* sharp hook first. |
