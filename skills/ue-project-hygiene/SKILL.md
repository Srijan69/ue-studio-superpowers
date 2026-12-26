---
name: ue-project-hygiene
description: Use when setting up a new Unreal Engine 5 project, naming/organizing assets or C++ Source folders, configuring Git LFS or Perforce, fixing redirectors, cleaning up test files, or enforcing team conventions.
---

# UE5 Project Hygiene

A tidy project compiles faster, breaks less, merges cleaner, and lets new teammates (and future-you) move immediately.

## Naming conventions (follow existing project rules first)

### Blueprint & Content asset prefixes
`BP_` Blueprint · `BPI_` interface · `BPC_` component · `WBP_` widget · `ABP_` anim BP · `AM_` montage · `BS_` blend space · `BT_`/`BB_` behavior tree/blackboard · `ST_` StateTree · `DA_` data asset · `DT_` data table · `CT_` curve table · `E_` enum · `S_` struct · `IA_` input action · `IMC_` mapping context · `M_`/`MI_` material/instance · `MF_` material function · `T_` texture (`_D`, `_N`, `_ORM`, `_E`) · `SM_`/`SK_` static/skeletal mesh · `NS_` Niagara · `MS_` MetaSound · `SC_` sound cue · `L_` level.

### C++ prefixes
`A` Actor · `U` UObject/Component/Subsystem/DataAsset · `F` Struct/plain class · `E` Enum · `I` Interface · `T` Template · `S` Slate widget · `b` boolean variables (`bIsAlive`). Functions are clear verbs (`ApplyDamage`).

## Folder layout (feature-based)

```text
Source/<Project>/
  <Project>.Build.cs
  Public/{Core,Characters,Combat,AI,UI,Data,Save}/
  Private/{Core,Characters,Combat,AI,UI,Data,Save,Tests}/

Content/<Project>/
  Core/          Characters/    Weapons/       Enemies/
  UI/            Levels/        Audio/         VFX/
  Data/          Materials/
Content/Sandbox/     throwaway prototypes, NEVER referenced by real content
Content/ThirdParty/  marketplace/vendor assets, kept unmodified
```

## Source control (hybrid BP + C++)

- **Git + Git LFS** (or Perforce/Plastic) for binary `.uasset` and `.umap` files — configure `.gitattributes` for LFS locking/binary handling from commit 1!
- **Never commit generated folders:** `Binaries/`, `Intermediate/`, `Saved/`, `DerivedDataCache/`, `.vs/`, `.idea/`, `*.sln`, `*.xcworkspace` (check `.gitignore`).
- Enable **One File Per Actor (OFPA)** on World Partition maps to minimize map lock conflicts.
- **Coordinate binary edits:** `.uasset`/`.umap` files cannot be text-merged. Small, focused commits save teams from lost work.
- **C++ rename safety:** commit reflected C++ renames together with their `Config/DefaultEngine.ini` Core Redirects (`ue-cpp-bp-integration`).

## Periodic cleanup routine

1. Check Reference Viewer & Size Map for orphan/bloated assets and unintended hard references.
2. Move/rename ONLY inside the Editor, then **Fix Up Redirectors**.
3. Purge `/Game/Sandbox` leftovers and obsolete test actors.
4. Remove `[DBG]` Print Strings, noisy `LogTemp` spam, and unused variables/includes.
5. Audit enabled plugins and `*.Build.cs` dependencies; drop unused ones.
6. Run full C++ rebuild (and occasional non-unity check) + compile all Blueprints cleanly.

## Rules

Never move/rename `.uasset` files in OS file explorer. Never leave `Test2`, `Copy_of_`, `NewVar_0` in production branches. Never edit marketplace content in place — subclass or copy into your own folder.
