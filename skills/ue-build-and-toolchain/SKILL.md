---
name: ue-build-and-toolchain
description: Use for UBT, UHT, modules, build scripts and Live Coding decisions. Use packaging guidance for cooking.
---

# UE5 Build and Toolchain

Knowing how UE5 builds saves hours of mysterious errors, broken Blueprints, and corrupted editor states.

## 1. Live Coding vs full build — strict decision table

| Change made | Live Coding (`Ctrl+Alt+F11`)? | Required action |
|---|---|---|
| Body-only `.cpp` edit (no header/signature change) | Yes (for quick iteration) | Still do a full clean build before committing/testing packaged |
| Adding/removing/changing `UPROPERTY` / `UFUNCTION` / `UENUM` / `USTRUCT` | **NO** | Close Editor → full UBT build → reopen Editor |
| Adding new `UCLASS` / `AActor` / `UActorComponent` / `USubsystem` | **NO** | Close Editor → full UBT build → reopen Editor |
| Changing constructor default subobjects (`CreateDefaultSubobject`) | **NO** | Close Editor → full UBT build → reopen Editor |
| Changing `.Build.cs`, `.Target.cs`, `.uproject`, `.uplugin` | **NO** | Close Editor → regenerate project files if IDE needs it → full build |
| Changing module/plugin loading phase or engine version | **NO** | Clean rebuild & verify affected assets |

> **Rule of thumb:** Never save Blueprints or levels while relying on Live-Coded header/reflection changes. When in doubt, close the editor and build cleanly.

## 2. `.Build.cs` dependency hygiene

- **`PublicDependencyModuleNames`:** modules whose types appear in your `Public/` headers (keep this minimal!).
- **`PrivateDependencyModuleNames`:** modules used *only* inside your `Private/` `.cpp` files or private headers (default here!).
- Common UE5 dependencies to verify before adding: `EnhancedInput`, `GameplayTags`, `GameplayAbilities`, `GameplayTasks`, `UMG`, `Slate`, `SlateCore`, `AIModule`, `NavigationSystem`, `Niagara`, `CommonUI`, `StateTreeModule`, `DataValidation`.
- **Editor-only modules** (e.g., `UnrealEd`, `ToolMenus`, `AssetTools`, `Blutility`): NEVER add them directly to a `Runtime` game module's unconditional deps — your **Shipping build will fail to compile/cook!** Either put them in a separate `Editor` module/plugin (`Type: "Editor"`), or guard with `if (Target.bBuildEditor)` inside `.Build.cs` and `#if WITH_EDITOR` in code.

## 3. Game module vs Plugin

- Put game-specific rules in your main game module (`Source/MyGame/`).
- Extract into a **Plugin** (`Plugins/MySystem/`) when the system is genuinely self-contained, reusable across projects, or needs its own clean Runtime + Editor module split (e.g., `MySystem` + `MySystemEditor`). Don't over-fragment a small game into 12 plugins on day one.

## 4. Keep compile times fast (IWYU & PCH)

- Keep `PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;` (UE5 default).
- Forward-declare in `.h`; include only what's used in `.cpp`.
- Beware Unity build "works on my machine" bugs: periodically test with **`bUseUnity = false`** (or `-DisableUnity`) in CI or before milestones to catch missing `#include`s early!
- Treat **new compiler warnings** in your own code as defects to fix now, not noise to ignore.

## 5. Building from command line (UBT & UAT)

From the project root, set `UE_ROOT` to the folder containing `Engine`. Substitute your actual Editor target and project filename. Check the platform wrapper exists in that engine distribution and verify the host SDK before building.

**Windows PowerShell**

```powershell
& "$env:UE_ROOT\Engine\Build\BatchFiles\Build.bat" MyGameEditor Win64 Development "-Project=$((Resolve-Path .\MyGame.uproject).Path)" -WaitMutex
```

**Linux Bash**

```bash
bash "$UE_ROOT/Engine/Build/BatchFiles/Linux/Build.sh" MyGameEditor Linux Development -Project="$PWD/MyGame.uproject" -WaitMutex
```

**macOS shell**

```bash
bash "$UE_ROOT/Engine/Build/BatchFiles/Mac/Build.sh" MyGameEditor Mac Development -Project="$PWD/MyGame.uproject" -WaitMutex
```

Windows installations may omit the Linux wrapper. Check the native host installation before using a command from another platform.

Package/Cook/Build via UAT (`RunUAT`):
```bash
"$UE_ROOT/Engine/Build/BatchFiles/RunUAT.sh" BuildCookRun \
  -project="$(pwd)/MyGame.uproject" \
  -platform=Linux -clientconfig=Development \
  -build -cook -stage -pak -archive \
  -archivedirectory="$(pwd)/Builds/Dev"
```
Always check exit code and search the log for `Warning:` and `Error:` lines produced by your module or content.

## 6. Regenerating project files & cleaning caches

- If `.Build.cs` changes or IDE loses IntelliSense/indexing, regenerate project files (right-click `.uproject` → Generate Project Files, or `-ProjectFiles`).
- Only delete `Intermediate/` and `Binaries/` when you have diagnosed a genuine stale-artifact issue (or after engine upgrades) — never as a blind first step on compile errors.

## Red flags

- Adding `UnrealEd` unconditionally to a Runtime module.
- Pressing Live Coding after adding a `UPROPERTY` and saving Blueprints.
- Putting every include into `PublicDependencyModuleNames` or a giant umbrella header.
- Shipping builds never tested until the final week.
