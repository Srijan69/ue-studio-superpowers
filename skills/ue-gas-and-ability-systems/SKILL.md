---
name: ue-gas-and-ability-systems
description: Use when deciding whether to adopt Unreal Engine 5's Gameplay Ability System (GAS), or when designing/implementing/debugging AbilitySystemComponents, AttributeSets, GameplayAbilities, GameplayEffects, GameplayCues, GameplayTags, GAS replication, and prediction.
---

# UE5 Gameplay Ability System (GAS)

GAS is Unreal's battle-tested framework for complex abilities, attributes, buffs, cooldowns, and predicted multiplayer combat — and a notorious **over-engineering trap** for tiny games.

## 1. Should you use GAS? (honest decision gate)

**Use GAS when you have 3+ of:**
- Many active abilities (10+) with shared costs, cooldowns, cancellation, blocking, and combo rules.
- Complex attribute math (base vs current, stacked buffs/debuffs, percentage + flat modifiers, resistances).
- Multiplayer with **client-side prediction** and authoritative validation.
- Designers/systems that heavily compose tags (`State.Stunned`, `Cooldown.Dash`, `Damage.Fire`).

**Skip GAS (use a clean `UActorComponent` + `GameplayTags` + Data Assets) when:**
- Solo/small game with 2–5 simple verbs (jump, sprint, shoot, interact).
- Single-player with simple HP/stamina/mana and no deep modifier stacking.
- Tight 2–4 week deadline where GAS boilerplate costs more than the entire game.

State your recommendation and the setup cost plainly before implementing.

## 2. Core GAS building blocks

| Piece | Role | Where it lives |
|---|---|---|
| `UAbilitySystemComponent` (ASC) | Owns abilities, attributes, active tags, handles prediction & replication | **PlayerState** for players that respawn/swap pawns; **Pawn/Character** for simple AI/enemies (never split ownership inconsistently!) |
| `UAttributeSet` | Holds `FGameplayAttributeData` (Health, MaxHealth, Stamina, AttackPower) + clamping/post-effect logic | Registered on ASC (subclass per domain, e.g., `UVitalsAttributeSet`) |
| `UGameplayAbility` (GA) | One discrete action/ability with cost, cooldown, tags, tasks (`UAbilityTask`) | Granted on server via `GiveAbility` (C++ or Data Asset ability set) |
| `UGameplayEffect` (GE) | Pure data modifying attributes and/or tags (Instant, Duration, Infinite, Periodic, `ExecCalc`) | Applied through ASC (`ApplyGameplayEffectSpecToSelf/Target`) |
| `UGameplayCue` (GC) | Non-authoritative audio/VFX/camera feedback triggered by `GameplayCue.*` tags | Cosmetic only — NEVER put gameplay damage/rules inside a Cue! |
| `FGameplayTag` | Hierarchical semantic labels (`Ability.Attack.Light`, `State.Dead`, `Effect.Buff.Haste`) | Defined in `DefaultGameplayTags.ini` / DataTable |

## 3. Critical GAS architecture rules

- **Initialize `InitAbilityActorInfo(OwnerActor, AvatarActor)` properly:**
  - Server: in `PossessedBy` (player) and `BeginPlay` (AI).
  - Client: call in `OnRep_PlayerState` when ASC is on `PlayerState`, or in `AcknowledgePossession` when ASC is on the `Pawn`/`Character`.
  - Missing/mismatched `InitAbilityActorInfo` is the #1 source of "ability works on server, fails on client" bugs!
- **Separate Base vs Current values in `UAttributeSet`:**
  - Clamp transient preview changes in `PreAttributeChange`.
  - Apply authoritative permanent clamping & death/UI reactions inside `PostGameplayEffectExecute` (meta attributes like `IncomingDamage` work great here!).
- **Replication mode choice (`SetReplicationMode`):**
  - `Full` → single-player or tiny co-op where everyone needs every GE.
  - `Mixed` → standard **player** ASC (owner gets full GEs for prediction; others get minimal cues/tags).
  - `Minimal` → **AI/NPC** ASC (saves huge bandwidth; no GE replication to clients, only attributes/tags/cues).
- **Never mutate Attributes directly from gameplay logic or BP** — always apply a `GameplayEffect` so buffs, replication, prediction, and logging stay consistent.
- **Avoid calling `GiveAbility` on clients** — grant abilities on the server only (`HasAuthority()`).
- **Always call `EndAbility(...)`** on every exit path (completion, interruption, cancel, invalid target), or the ability stays stuck forever!

## 4. Common GAS pitfalls

- Forgot `GameplayAbilities`, `GameplayTags`, `GameplayTasks` in `.Build.cs`.
- Forgot `AbilitySystemGlobals::Get().InitGlobalData()` (modern UE5 usually calls this automatically in `UAssetManager` — double-check your engine version / custom `AssetManager`).
- `InstancedPerActor` vs `InstancedPerExecution` mismatch causing stale state between casts.
- Putting authoritative hit detection or damage inside a `GameplayCue`.
- Forgetting `GAMEPLAYATTRIBUTE_REPNOTIFY` macro in `OnRep_*` attribute callbacks (breaks client prediction rollback!).
- Testing only in single-player PIE — always test **Listen/Dedicated Server + Client** if networked.

## 5. Debugging GAS

Console commands in PIE:
- `showdebug abilitysystem` (cycle targets with `AbilitySystem.Debug.NextTarget`) — inspect active tags, attributes, granted abilities, active GEs.
- `AbilitySystem.Debug.NextCategory` to toggle Attributes / GameplayEffects / Abilities views.
- Verify GameplayTags exist in Project Settings → Gameplay Tags (no typos / unregistered strings).
