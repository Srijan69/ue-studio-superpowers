---
name: ue-cpp-bp-integration
description: Use for C++ and Blueprint boundaries, reflected API exposure and Core Redirects. Skip native-only logic.
---

# UE5 C++ & Blueprint Integration (Hybrid Architecture)

The strongest UE5 teams don't choose "all Blueprint" or "all C++." They draw a **clean, thin, stable seam** between them so engineers move safely and designers move fast.

## The golden layering model

```text
[ Data Layer ]      Data Assets, Data Tables, Curves, Gameplay Tags, Input Configs
      ▲
[ Blueprint Layer ] Composition, VFX/Audio/Anim wiring, UI layout, level events, fast prototyping
      ▲
[ C++ Layer ]       Base classes, Subsystems, Components, Contracts, Replication/GAS, Loops, Tests
```

**Dependency arrow rule:** Blueprint depends on C++. **C++ should almost never hard-depend on specific Blueprint assets.**
- Never `ConstructorHelpers::FClassFinder` or hard-code `/Game/MyGame/BP_Hero` paths inside C++ constructors unless you have an airtight reason — it creates brittle boot-time hard loads and breaks on asset moves.
- Instead, declare `UPROPERTY(EditDefaultsOnly) TSubclassOf<AMyProjectile> ProjectileClass;` (or `TSoftClassPtr<>`) in C++, and assign the Blueprint child inside the editor/Data Asset.

## Choosing the right `UFUNCTION` contract

| Scenario | Specifier |
|---|---|
| Action invoked from BP, implemented in C++ | `BlueprintCallable` |
| Side-effect-free math/getter used in BP | `BlueprintPure` (**never mutate state!**) |
| Hook C++ defines *no* default body for; BP *must* implement | `BlueprintImplementableEvent` |
| Hook C++ defines a default `_Implementation()` body; BP may override/extend via `Call Parent` | `BlueprintNativeEvent` |
| Helper usable from any Blueprint graph without an instance | `UBlueprintFunctionLibrary` + `static UFUNCTION(BlueprintCallable)` |

## Designer-friendly `UPROPERTY` specifiers

- `EditDefaultsOnly` for class archetype tuning (prevent accidental per-instance drift on placed actors).
- `EditInstanceOnly` for level-specific overrides (door target, patrol route).
- `VisibleInstanceOnly` for runtime inspection in PIE without letting designers edit live values by mistake.
- Always add `Category="Group|Subgroup"`, helpful `ToolTip` (or doc comment `/** ... */`), and `meta=(ClampMin="...", UIMin="...", UIMax="...")`.
- Use `meta=(AllowPrivateAccess="true")` so fields stay `private` in C++ while readable by BP.
- Use `meta=(BindWidget)` / `BindWidgetOptional` in `UUserWidget` base classes to keep UI logic cleanly decoupled from designer layout.

## Preventing silent data loss: Core Redirects

Renaming or removing a reflected C++ `UCLASS`, `USTRUCT`, `UENUM`, `UPROPERTY`, or `UFUNCTION` **silently breaks Blueprint pins and wipes saved values in `.uasset`/`.umap` files** unless you add Core Redirects in `Config/DefaultEngine.ini`:

```ini
[CoreRedirects]
+ClassRedirects=(OldName="/Script/MyGame.OldHealthComp",NewName="/Script/MyGame.HealthComponent")
+PropertyRedirects=(OldName="/Script/MyGame.HealthComponent.HP",NewName="/Script/MyGame.HealthComponent.CurrentHealth")
+FunctionRedirects=(OldName="/Script/MyGame.HealthComponent.Hurt",NewName="/Script/MyGame.HealthComponent.ApplyDamage")
+EnumRedirects=(OldName="/Script/MyGame.EOldState",NewName="/Script/MyGame.ECombatState")
```

The reflected class name omits the `U` prefix. For this combined rename, both member redirects use the **new** owner. Keep compatible field types and function signatures. For a changed signature, supply a compatible wrapper or migrate the pins explicitly.

1. Record nondefault values and a representative connected call. Back up affected assets and close the editor.
2. Add the redirects alongside the source rename, update native callers and rebuild the Editor target.
3. Reopen a sample child before any bulk resave. Check its parent, overrides and pins, compile it, then execute the call. Stop if anything reset. In a UE 5.8.4 sample, an HP override of 73 survived and a call with damage 8 left 65.
4. Verify remaining assets and placed instances, resave, reopen and test in PIE. Retain redirects while supported branches, saves or assets may still use old names.

## Live Coding vs full rebuild (the boundary trap)

- **Safe with Live Coding (`Ctrl+Alt+F11`):** editing method bodies inside `.cpp` files when **zero** header signatures, `UCLASS`/`USTRUCT`/`UPROPERTY`/`UFUNCTION` layouts, constructors, or `.Build.cs` changed.
- **NOT safe with Live Coding — close editor and rebuild via IDE/UBT:**
  - Adding/removing/renaming `UPROPERTY` or `UFUNCTION`
  - Changing struct/class member layout or inheritance
  - Adding a new `UCLASS` / `UENUM` / `USTRUCT`
  - Modifying `.Build.cs` / `.Target.cs` / plugins
  - Saving Blueprints against a Live-Coded layout (can corrupt the `.uasset`!)

## Common hybrid pitfalls

- **Double-ticking:** parent C++ enables Tick *and* child BP has an empty `Event Tick` node. Disable `PrimaryActorTick.bCanEverTick` in C++ if unused, and delete empty BP Event Tick nodes.
- **Forgetting `Super::`:** child BP overrides `BeginPlay` or a `BlueprintNativeEvent` without calling `Parent: BeginPlay` — silently breaks C++ setup.
- **Storing heavy state in both BP and C++:** pick **one** source of truth.
- **Circular hard references:** C++ class spawns BP_A, BP_A references BP_B, BP_B casts to BP_C. Break cycles with C++ base classes, interfaces, and soft pointers.

## References

- `references/boundary-decision-matrix.md`: feature-by-feature table showing what lives in C++, Blueprint, and Data across common game systems.
