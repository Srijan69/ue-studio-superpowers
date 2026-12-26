---
name: ue-data-and-save-systems
description: Use when designing data-driven systems (Data Assets, Data Tables, Curve Tables, Structs, Enums, Gameplay Tags), Asset Manager async loading, SaveGame architecture, save versioning/migration, settings separation, or Data Validation in Unreal Engine 5 (Blueprint or C++).
---

# UE5 Data and Save Systems

Put numbers, content definitions, and balance curves in **data**, not hardcoded in graphs or `.cpp` constants. Decide persistence rules before building systems that depend on them.

## 1. Choose the right data container

| Need | Container |
|---|---|
| Unique entity/config with mixed fields & asset refs (weapon, enemy, ability, level) | **`UPrimaryDataAsset`** (supports Asset Manager scanning/async loading) or `UDataAsset` |
| Many rows sharing one schema (loot tables, dialogue lines, balance sheets, CSV import) | **`UDataTable`** (`FTableRowBase` struct in C++ or Struct in BP) |
| Scaling/progression math (XP curves, falloff, difficulty scaling) | **`UCurveFloat` / `UCurveTable`** |
| Small fixed value bundle | `USTRUCT()` / Struct |
| Fixed closed set of states/types | `UENUM()` / Enum |
| Hierarchical open-ended semantic labels (`Item.Weapon.Rifle`, `Damage.Fire`) | **`FGameplayTag` / `GameplayTagContainer`** |
| Global project-wide tunables | **`UDeveloperSettings`** (C++) or config Data Asset |

Reference heavy meshes/textures/sounds via **soft pointers (`TSoftObjectPtr` / Soft Object Reference)** and load asynchronously so opening a menu or inventory doesn't load 2 GB synchronously.

## 2. Validate designer data early

- In C++: override `IsDataValid(FDataValidationContext& Context)` (within `#if WITH_EDITOR`) on `UPrimaryDataAsset` subclasses (e.g., reject zero MaxHealth, empty DisplayName, missing icon) so errors fire on save and in CI!
- In Blueprint: use Editor Utility / Data Validation rules to catch broken tables before playtests.

## 3. SaveGame architecture & migration (non-negotiable)

1. **Persist the minimum:** save canonical IDs/state (tags, `FPrimaryAssetId`, GUIDs, counts, unlocked flags, checkpoint ID) — **never** save live `UObject*` / `AActor*` pointers!
2. **Version from day one:** store `int32 SaveVersion = 1;` inside your `USaveGame` subclass and write explicit migration steps (`v1 → v2 → v3`) whenever schema changes.
3. **Separate Settings from Progress:** graphics/audio/keybinds belong in `GameUserSettings` or a dedicated settings slot — resetting a save slot must not wipe accessibility or audio settings!
4. **Single owner:** route Save/Load through one `UGameInstanceSubsystem` (or `GameInstance`). Individual actors/components expose clean snapshot structs (via `ISaveableInterface` / `BPI_Saveable`).
5. **Async & safe moments:** write asynchronously (`AsyncSaveGameToSlot` in C++ or async BP node) at checkpoints/menus/throttled autosaves — consider writing to a backup slot or rolling slots to protect against crashes mid-write.
6. **Handle failure gracefully:** missing, unreadable, or newer-version save files must show a clear user-facing message and safe fallback instead of silently crashing or overwriting the user's file!
7. **Core Redirects** protect serialized properties if you rename fields in C++ (`ue-cpp-bp-integration`).

## 4. Save/Load test checklist

New game · save → quit → relaunch → exact state restored · load across different levels · load legacy `SaveVersion` (migration test — ideally automated in C++!) · corrupted/empty file handling · delete slot · mid-gameplay load cleanup · multiplayer player-id key separation (if applicable).

## 5. Balance workflow

Keep numbers in Data Tables/Curve Tables/Data Assets with notes explaining *why* a value exists. Log playtest outcomes (time-to-kill, deaths per room, currency earned/spent) and adjust data — never tune blind.
