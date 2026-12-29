---
name: blueprint-architecture
description: Use for Blueprint ownership, interfaces, components and graph design. For broken graphs use blueprint-debugging.
---

# Blueprint Architecture

Blueprints are real production code. Structure them so the project stays readable, fast, and safe at 300+ assets — not just 30.

## Where does each concern live?

| Concern | Home |
|---|---|
| Match rules, spawning, win/lose | `GameMode` (server-only in multiplayer) |
| Shared replicated match state | `GameState` |
| Input routing, UI ownership, camera/possession | `PlayerController` |
| Player body, movement, local abilities | `Character` / `Pawn` |
| Per-player persistent match stats | `PlayerState` |
| Cross-level orchestration, save/settings | `GameInstance` or `GameInstanceSubsystem` |
| Presentation only (zero core game rules) | `HUD` / `Widget Blueprints` |
| Reusable actor behaviour (health, interaction, inventory) | `Actor Component` (`BPC_` or C++ base) |
| Static definitions & tuning | `Data Asset` / `Data Table` / `Curve Table` |

## Communication patterns

| Need | Use |
|---|---|
| "Can this actor be interacted with / damaged?" | Blueprint Interface (`BPI_`) or C++ `UInterface` |
| "Something happened; listeners react" | Event Dispatcher / multicast delegate |
| Parent → owned child call | Cached direct reference |
| Global/world-scoped lookup | Subsystem (NOT `Get All Actors Of Class`) |
| Open-ended categories/states/damage types | Gameplay Tags |

Avoid long cast chains to concrete Blueprint classes (`Cast To BP_PlayerCharacter`). A single hard cast forces Unreal to load the target's entire asset dependency tree into memory. Use interfaces, base C++ classes, soft references, and async loading.

## Core Blueprint defaults

- **Composition over inheritance:** put reusable behaviours in components (`BPC_Health`, `BPC_Interactor`, `BPC_Inventory`).
- **Data-driven variety:** vary enemies, weapons, and items through Data Assets rather than copy-pasted Blueprint subclasses.
- **Enhanced Input everywhere:** Input Actions (`IA_`) + Mapping Contexts (`IMC_`). Never hard-code keyboard keys in gameplay graphs.
- **Exposed tuning knobs:** mark designer-facing variables Instance Editable / Expose on Spawn where appropriate, group in Categories, add Tooltips, set sensible defaults.
- **Decide multiplayer on day one:** replication rules change ownership and graph flow completely (`ue-multiplayer-and-replication`).
- **GAS pragmatically:** for small games with a few abilities, a focused component is faster and clearer. Adopt GAS when you need many abilities, attribute modifiers, buffs, cooldowns, tags, and prediction (`ue-gas-and-ability-systems`).

## Blueprint hygiene

- **Functions** for pure/reusable logic with clear inputs & outputs.
- **Macros** sparingly (never duplicate large latent graphs everywhere).
- **Collapsed Graphs & Comment Boxes** with clear titles for readability.
- Clear naming: PascalCase, booleans prefixed with `b` (`bIsSprinting`), verbs for functions (`ApplyDamage`). Never leave `NewVar_0` or `Function_1`.
- Prefer **Timelines, Timers (`Set Timer by Event/Function`), and events** over Tick. If Tick is unavoidable, lower tick interval and disable Tick when idle.
- Keep **Construction Script** lightweight — avoid heavy loops, spawning gameplay state, or expensive traces.
- Validate references with `Is Valid` **where optionality is real** (don't hide broken ownership invariants with silent `Is Valid` walls).
- Remove or gate debug `Print String` nodes before merging.

## Example clean patterns

- **Interaction:** `BPC_Interactor` traces/overlaps → checks `Does Implement Interface (BPI_Interactable)` → sends `Interact(Instigator)`. Each interactable owns its own response.
- **Health:** `BPC_Health` (or C++ `UHealthComponent`) owns `CurrentHealth`/`MaxHealth`, `ApplyDamage`, and dispatches `OnDamaged`/`OnDied`. UI, audio, and VFX bind to dispatchers — zero polling.

For the complete input, trace, interface, feedback and test sequence see [the interaction example](references/interaction.md).

## When to promote a piece to C++

See `ue-cpp-bp-integration`: promote **only the bottleneck or fragile core** (tight loops, math, 150+ node graphs, merge-conflict hotspots, unit-test needs, replication/GC control) and keep visual orchestration and tuning in Blueprint.

## Red flags

| Thought | Reality |
|---|---|
| "I'll cast to `BP_Player` everywhere" | Hard reference coupling + memory bloat. Use interfaces or a thin base class. |
| "I'll just put it on Tick" | Use events, overlaps, timers, or dispatchers. |
| "I'll put damage logic inside the Widget" | Widgets display state and emit player intents. |
| "I'll duplicate `BP_Enemy` and tweak numbers" | Drive variants from Data Assets. |
