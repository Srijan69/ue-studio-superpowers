---
name: ue-cpp-architecture
description: Use when writing, designing, or refactoring Unreal Engine 5 C++ code — including UCLASS/UPROPERTY/UFUNCTION/USTRUCT/UENUM reflection, garbage-collection-safe pointers (TObjectPtr, TWeakObjectPtr, TSoftObjectPtr), Subsystems, Actor Components, UInterfaces, delegates, module layout, IWYU, and const-correct UE5 C++ standards.
---

# UE5 C++ Architecture

Unreal C++ is **not** generic standard C++. Follow UE5's reflection, object lifecycle, garbage collection, and module architecture — fighting them causes crashes, leaks, and broken serialization.

## 1. Pick the right UE5 base type

| Need | Base class / type | Key rule |
|---|---|---|
| Plain data, math, small value type | `USTRUCT()` / plain `F`-struct | Value semantics; no `UObject` lifecycle; copyable |
| Lightweight reflected object (no transform/tick) | `UObject` | Created via `NewObject<>`, owned by GC-traced `UPROPERTY` |
| Placed/spawned world entity | `AActor` | Spawned via `GetWorld()->SpawnActor<>` |
| Reusable gameplay behaviour | `UActorComponent` / `USceneComponent` | Attach to actors; expose `BlueprintSpawnableComponent` |
| World-scoped singleton/manager | `UWorldSubsystem` | Auto lifecycle per world (check `DoesSupportWorldType`) |
| Cross-level session service | `UGameInstanceSubsystem` | Survives level travel; great for save/audio/match flow |
| Per-local-player service | `ULocalPlayerSubsystem` | Input, UI, local settings (multiplayer/split-screen safe) |
| Static definitions / tuning asset | `UPrimaryDataAsset` / `UDataAsset` | Editable in Content Browser; supports Asset Manager |
| Project-wide config settings | `UDeveloperSettings` | Shows in Project Settings; read via `GetDefault<T>()` |
| Cross-class capability contract | `UINTERFACE()` / `I`-interface | Decouples systems without concrete class includes |

Prefer **Subsystems** over custom static singletons or bloating `GameInstance`. Prefer **Components** over deep inheritance hierarchies (`ACharacter` → 6 subclasses).

## 2. Pointer & Garbage Collection (GC) safety — non-negotiable

| Situation | Use |
|---|---|
| Reflected owning/strong `UObject` member in a `UCLASS`/`USTRUCT` (UE5) | `UPROPERTY()` + `TObjectPtr<UMyType>` |
| Non-owning cached reference (may be destroyed externally) | `TWeakObjectPtr<UMyType>` (always check `.IsValid()`) |
| Lazy/async asset reference (prevents loading whole dependency trees) | `TSoftObjectPtr<T>` or `TSoftClassPtr<T>` |
| Class picker / spawnable subclass constraint | `TSubclassOf<ABaseActor>` |
| Non-UObject heap ownership | `TUniquePtr<T>` or `TSharedPtr<T>` / `TSharedRef<T>` (NOT for `UObject`s!) |
| Local function variable pointing to live `UObject` | Raw `UMyType*` (safe only on stack within synchronous call) |

**Hard rules:**
- **Never** store a raw `UObject*` or `AActor*` as a class member without `UPROPERTY()` or `TWeakObjectPtr` — GC will silently collect it or null/dangle it.
- **Never** use `delete` or `std::unique_ptr` on a `UObject`; let GC collect it (or call `Destroy()` for `AActor`).
- **Never** access `GetWorld()`, spawn actors, or run gameplay queries inside a **UObject constructor** — constructors run for the Class Default Object (CDO) at engine startup! Use `BeginPlay()` or `Initialize()`.
- Prefer `IsValid(Obj)` over simple `Obj != nullptr` for `UObject*` / `AActor*` that may be pending destruction.

## 3. Reflection & exposure discipline

- Always check **`UCLASS()`, `USTRUCT()`, `UENUM()`, `GENERATED_BODY()`** placement and keep `#include "MyFile.generated.h"` as the **last** `#include` in the header.
- Specify `EditDefaultsOnly` vs `EditInstanceOnly` vs `EditAnywhere` intentionally — don't slap `EditAnywhere` on everything.
- Use `BlueprintReadOnly` + `meta=(AllowPrivateAccess="true")` on `private` fields (UHT requires `AllowPrivateAccess` for Blueprint exposure on private members) rather than exposing mutable public state.
- Use `Category`, `ToolTip`, `ClampMin`/`ClampMax`, `UIMin`/`UIMax`, and `EditCondition` so designers get safe editor UX.
- Never mark a mutating function `BlueprintPure`! Pure nodes re-execute for *every* connected output pin.

## 4. Interfaces & Delegates

- **Interfaces (`UINTERFACE`):** declare `BlueprintNativeEvent` (or `BlueprintImplementableEvent`) for cross-layer calls; invoke using `IMyInterface::Execute_MyFunc(Target, ...)`, NEVER `Target->MyFunc(...)` directly (which skips Blueprint implementations!).
- **Delegates:**
  - C++-only fast notifications: `DECLARE_MULTICAST_DELEGATE_*` (supports lambdas, `AddUObject`, `AddWeakLambda`).
  - BP-bindable notifications: `DECLARE_DYNAMIC_MULTICAST_DELEGATE_*` + `UPROPERTY(BlueprintAssignable)`.
  - Always unbind cleanly (`EndPlay` / `Deinitialize`) or use weak bindings to prevent dangling callbacks.

## 5. Header hygiene, IWYU & compile speed

- Follow **Include What You Use (IWYU)** — include every type's header directly in `.cpp` where used.
- In `.h` files, **forward-declare** classes (`class UStaticMeshComponent;`) instead of `#include`-ing heavy headers.
- Include only the `.generated.h`, minimal base class headers, and value types laid out by value in the header.
- Use `const` on getters, query methods, and reference parameters (`const FVector&`, `const FGameplayTag&`).
- Pass small scalar types (`bool`, `float`, `double`, `int32`) by value; pass `FString`, `TArray`, `FGameplayTag`, and UE5 Large World Coordinates vectors (`FVector2D` is 16 bytes, `FVector` is 24 bytes) by `const T&`.
- Mark module-exported classes/functions used by other modules with `MYGAME_API`.
- Use UE containers (`TArray`, `TMap`, `TSet`, `FName`, `FString`, `FText`) — use `FText` for player-facing localized text, `FName` for fast IDs, `FString` for manipulation/logs.
- Use `Reserve()` when appending known counts; avoid modifying `TArray` forward during range-for iteration.

## 6. Module layout & naming

```text
Source/
  MyGame/
    MyGame.Build.cs
    Public/          # API headers intended for other modules/plugins
      Core/
      Combat/
    Private/         # Implementation .cpp and private headers
      Core/
      Combat/
```
Prefixes: `A` (Actor), `U` (UObject/Component/Subsystem), `F` (Struct/plain type), `E` (Enum), `I` (Interface), `T` (Template), `S` (Slate widget), `b` (boolean member).

## 7. Quick self-check before finalizing C++ code

- All member `UObject` pointers GC-safe (`UPROPERTY` + `TObjectPtr`, or `TWeakObjectPtr`)?
- Zero gameplay/world logic inside constructor (CDO-safe)?
- `.generated.h` is last include; headers forward-declared?
- Clean separation of `FName` / `FString` / `FText`?
- `UInterface` invoked via `Execute_` when BP-implementable?
- Editor restart/full build flagged for header/reflection changes?

## References

- `references/cpp-patterns-and-snippets.md`: verified UE5 C++ patterns (ActorComponent with delegate, `UWorldSubsystem`, `UInterface`, `UPrimaryDataAsset`, async soft loading).
