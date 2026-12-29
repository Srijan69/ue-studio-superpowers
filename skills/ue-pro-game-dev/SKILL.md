---
name: ue-pro-game-dev
description: Use for multi-discipline UE5 work connecting player experience, engineering and delivery. Skip single-domain tasks.
---

# UE Pro Game Developer

Use this when a decision in one discipline changes the work in another. For example, a parry window affects animation readability, network authority and the demo schedule.

## Coordinate a playable slice

1. State the player action, the cue they rely on and the observable result. Check the project version, existing systems, target platform and deadline. Resolve any open design decision before building.
2. Identify what must agree across teams. Name the owner of state, the event that drives presentation, who edits tuning data and what happens on interruption or failure. For multiplayer, specify authority and the remote player's experience.
3. Choose the smallest playable proof. Order work by dependency, assign a test to each handoff, and identify the first cut if the schedule slips.
4. Verify one end-to-end path and a failure path. Report which builds, assets and player observations support the decision and what remains untested.

## Example handoff

For a parry demo, agree on one enemy tell and a success cue. The combat component validates timing and spends stamina. Animation and UI consume its result. Store the window in attack data. Test early, on-time and late inputs against one attack, then compare the player's explanation with the recorded result. Defer extra enemy variants until testers can distinguish a miss from a stamina failure.

For deeper player critique use [game-designer-mindset](../game-designer-mindset/SKILL.md). For engineering trade-offs use [game-developer-mindset](../game-developer-mindset/SKILL.md).
