---
name: ue-gas-and-ability-systems
description: Use for GAS adoption, ability setup, effects and prediction. Skip unrelated gameplay tag lookup.
---

# UE5 Gameplay Ability System (GAS)

GAS is Unreal's battle-tested framework for complex abilities, attributes, buffs, cooldowns, and predicted multiplayer combat — and a notorious **over-engineering trap** for tiny games.

## Should you use GAS?

**Consider GAS when several of these needs overlap**
- Many active abilities (10+) with shared costs, cooldowns, cancellation, blocking, and combo rules.
- Complex attribute math (base vs current, stacked buffs/debuffs, percentage + flat modifiers, resistances).
- Multiplayer with **client-side prediction** and authoritative validation.
- Designers/systems that heavily compose tags (`State.Stunned`, `Cooldown.Dash`, `Damage.Fire`).

**Skip GAS (use a clean `UActorComponent` + `GameplayTags` + Data Assets) when:**
- Solo/small game with 2–5 simple verbs (jump, sprint, shoot, interact).
- Single-player with simple HP/stamina/mana and no deep modifier stacking.
- Tight 2–4 week deadline where GAS boilerplate costs more than the entire game.

State your recommendation and the setup cost plainly before implementing.

For an existing GAS project or after choosing GAS, consult [setup, ownership, prediction and debugging](references/setup-and-pitfalls.md).
