# UE5 C++ Patterns and Snippets

Reference patterns following modern Unreal Engine 5 conventions (UE 5.3–5.5+). Always check your project's exact engine version and module API macro (`MYGAME_API`).

## 1. Reusable `UActorComponent` with Dynamic Multicast Delegate

```cpp
// Source/MyGame/Public/Combat/HealthComponent.h
#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "HealthComponent.generated.h"

class AActor;
class UHealthComponent;

DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(
    FOnHealthChangedSignature,
    UHealthComponent*, HealthComp,
    float, NewHealth,
    float, Delta
);

DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(
    FOnDiedSignature,
    UHealthComponent*, HealthComp,
    AActor*, Killer
);

UCLASS(ClassGroup=(Combat), meta=(BlueprintSpawnableComponent))
class MYGAME_API UHealthComponent : public UActorComponent
{
    GENERATED_BODY()

public:
    UHealthComponent();

    UFUNCTION(BlueprintCallable, Category="Health")
    void InitializeHealth(float InMaxHealth);

    UFUNCTION(BlueprintCallable, Category="Health")
    float ApplyDamage(float Amount, AActor* InstigatorActor);

    UFUNCTION(BlueprintPure, Category="Health")
    float GetHealth() const { return CurrentHealth; }

    UFUNCTION(BlueprintPure, Category="Health")
    float GetMaxHealth() const { return MaxHealth; }

    UFUNCTION(BlueprintPure, Category="Health")
    bool IsDead() const { return bIsDead; }

    UPROPERTY(BlueprintAssignable, Category="Health")
    FOnHealthChangedSignature OnHealthChanged;

    UPROPERTY(BlueprintAssignable, Category="Health")
    FOnDiedSignature OnDied;

protected:
    virtual void BeginPlay() override;

private:
    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Health", meta=(ClampMin="1.0", AllowPrivateAccess="true"))
    float MaxHealth = 100.f;

    UPROPERTY(VisibleInstanceOnly, BlueprintReadOnly, Category="Health", meta=(AllowPrivateAccess="true"))
    float CurrentHealth = 0.f;

    UPROPERTY(VisibleInstanceOnly, BlueprintReadOnly, Category="Health", meta=(AllowPrivateAccess="true"))
    bool bIsDead = false;
};
```

```cpp
// Source/MyGame/Private/Combat/HealthComponent.cpp
#include "Combat/HealthComponent.h"

UHealthComponent::UHealthComponent()
{
    PrimaryComponentTick.bCanEverTick = false; // Event-driven by default
}

void UHealthComponent::BeginPlay()
{
    Super::BeginPlay();
    InitializeHealth(MaxHealth);
}

void UHealthComponent::InitializeHealth(float InMaxHealth)
{
    MaxHealth = FMath::Max(1.f, InMaxHealth);
    CurrentHealth = MaxHealth;
    bIsDead = false;
}

float UHealthComponent::ApplyDamage(float Amount, AActor* InstigatorActor)
{
    if (bIsDead || Amount <= 0.f)
    {
        return 0.f;
    }

    const float PreviousHealth = CurrentHealth;
    CurrentHealth = FMath::Clamp(CurrentHealth - Amount, 0.f, MaxHealth);
    const float Applied = PreviousHealth - CurrentHealth;

    if (Applied > 0.f)
    {
        OnHealthChanged.Broadcast(this, CurrentHealth, -Applied);
    }

    if (CurrentHealth <= 0.f && !bIsDead)
    {
        bIsDead = true;
        OnDied.Broadcast(this, InstigatorActor);
    }

    return Applied;
}
```

## 2. `UInterface` Callable from Both C++ and Blueprint

```cpp
// Source/MyGame/Public/Interaction/InteractableInterface.h
#pragma once

#include "CoreMinimal.h"
#include "UObject/Interface.h"
#include "InteractableInterface.generated.h"

class AActor;

UINTERFACE(MinimalAPI, Blueprintable)
class UInteractableInterface : public UInterface
{
    GENERATED_BODY()
};

class MYGAME_API IInteractableInterface
{
    GENERATED_BODY()

public:
    UFUNCTION(BlueprintNativeEvent, BlueprintCallable, Category="Interaction")
    bool CanInteract(AActor* Interactor) const;

    UFUNCTION(BlueprintNativeEvent, BlueprintCallable, Category="Interaction")
    void Interact(AActor* Interactor);
};
```

C++ classes implementing `IInteractableInterface` override `virtual bool CanInteract_Implementation(AActor* Interactor) const override;` and `virtual void Interact_Implementation(AActor* Interactor) override;`.

Always invoke through `Execute_`, never directly via `->`:

```cpp
if (IsValid(TargetActor) && TargetActor->Implements<UInteractableInterface>())
{
    if (IInteractableInterface::Execute_CanInteract(TargetActor, InstigatorActor))
    {
        IInteractableInterface::Execute_Interact(TargetActor, InstigatorActor);
    }
}
```

## 3. `UWorldSubsystem` (Zero-Singleton World Registry)

```cpp
// Source/MyGame/Public/Core/CombatEncounterSubsystem.h
#pragma once

#include "CoreMinimal.h"
#include "Subsystems/WorldSubsystem.h"
#include "CombatEncounterSubsystem.generated.h"

class AActor;

UCLASS()
class MYGAME_API UCombatEncounterSubsystem : public UWorldSubsystem
{
    GENERATED_BODY()

public:
    virtual bool DoesSupportWorldType(const EWorldType::Type WorldType) const override;

    UFUNCTION(BlueprintCallable, Category="Encounter")
    void RegisterEnemy(AActor* Enemy);

    UFUNCTION(BlueprintCallable, Category="Encounter")
    void UnregisterEnemy(AActor* Enemy);

    UFUNCTION(BlueprintPure, Category="Encounter")
    int32 GetActiveEnemyCount() const { return ActiveEnemies.Num(); }

private:
    UPROPERTY()
    TArray<TWeakObjectPtr<AActor>> ActiveEnemies;
};
```

> Notes: implement `DoesSupportWorldType`, `RegisterEnemy`, and `UnregisterEnemy` in `CombatEncounterSubsystem.cpp` (missing definitions cause `LNK2019`). Use `TWeakObjectPtr` so destroyed actors never keep dangling entries; clean stale entries on read/register if needed. In `DoesSupportWorldType`, return `WorldType == EWorldType::Game || WorldType == EWorldType::PIE;` so it stays out of editor preview worlds. (`UPROPERTY()` is optional on `TWeakObjectPtr` unless you want reflection/inspection, whereas it is **mandatory** on strong `TObjectPtr<T>` fields.)

## 4. `UPrimaryDataAsset` with Soft References

Requires `"GameplayTags"` in your module's `*.Build.cs` dependencies (for `FGameplayTag`).

```cpp
// Source/MyGame/Public/Data/WeaponDataAsset.h
#pragma once

#include "CoreMinimal.h"
#include "Engine/DataAsset.h"
#include "GameplayTagContainer.h"
#include "WeaponDataAsset.generated.h"

class USkeletalMesh;
class USoundBase;

UCLASS(BlueprintType)
class MYGAME_API UWeaponDataAsset : public UPrimaryDataAsset
{
    GENERATED_BODY()

public:
    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Identity")
    FText DisplayName;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Identity")
    FGameplayTag WeaponTag;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Stats", meta=(ClampMin="0.0"))
    float BaseDamage = 25.f;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Assets")
    TSoftObjectPtr<USkeletalMesh> WeaponMesh;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Assets")
    TSoftObjectPtr<USoundBase> FireSound;
};
```

## 5. Async Loading a Soft Reference Safely

```cpp
#include "Engine/AssetManager.h"
#include "Engine/StreamableManager.h"

void UMyLoaderComponent::RequestWeaponMesh(TSoftObjectPtr<USkeletalMesh> SoftMesh)
{
    if (StreamableHandle.IsValid())
    {
        StreamableHandle->CancelHandle();
        StreamableHandle.Reset();
    }

    if (SoftMesh.IsNull())
    {
        return;
    }

    if (USkeletalMesh* AlreadyLoaded = SoftMesh.Get())
    {
        OnMeshReady(AlreadyLoaded);
        return;
    }

    FStreamableManager& Streamable = UAssetManager::GetStreamableManager();
    TWeakObjectPtr<UMyLoaderComponent> WeakThis(this);

    StreamableHandle = Streamable.RequestAsyncLoad(
        SoftMesh.ToSoftObjectPath(),
        FStreamableDelegate::CreateLambda([WeakThis, SoftMesh]()
        {
            if (UMyLoaderComponent* StrongThis = WeakThis.Get())
            {
                if (USkeletalMesh* LoadedMesh = SoftMesh.Get())
                {
                    StrongThis->OnMeshReady(LoadedMesh);
                }
                else
                {
                    StrongThis->OnMeshLoadFailed(SoftMesh.ToSoftObjectPath());
                }
            }
        })
    );
}
```

For latest-request-wins behavior, cancel the previous request even when the next mesh is already loaded or null. Store `TSharedPtr<FStreamableHandle> StreamableHandle;` as a member and call `StreamableHandle->CancelHandle()` before resetting it in `EndPlay` (dropping the handle only releases its keep-alive reference; it does not cancel an in-flight load by itself). If multiple concurrent loads may overlap, track handles in a `TMap`/`TArray` instead of overwriting a single handle.
