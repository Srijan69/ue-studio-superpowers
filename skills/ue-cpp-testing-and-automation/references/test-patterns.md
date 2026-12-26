# UE5 Automation Test Patterns

> **Engine version note:** In UE 5.5+, `EAutomationTestFlags` became a scoped `enum class` and the combined mask constants moved to `EAutomationTestFlags_ApplicationContextMask` / `EAutomationTestFlags_FilterMask`. Individual flags (`EAutomationTestFlags::EditorContext | EAutomationTestFlags::ProductFilter`) remain valid across UE 5.3–5.5+. Always verify exact enum definitions in your installed `Misc/AutomationTest.h`.

## 1. Pure Unit Test (`IMPLEMENT_SIMPLE_AUTOMATION_TEST`)

```cpp
// Source/MyGame/Private/Tests/HealthComponentTest.cpp
#include "Misc/AutomationTest.h"

#if WITH_DEV_AUTOMATION_TESTS

#include "Combat/HealthComponent.h"

IMPLEMENT_SIMPLE_AUTOMATION_TEST(
    FHealthClampOverkillTest,
    "MyGame.Combat.Health.ClampsAtZeroAndKillsOnce",
    EAutomationTestFlags::EditorContext | EAutomationTestFlags::ProductFilter
)

bool FHealthClampOverkillTest::RunTest(const FString& Parameters)
{
    // Arrange
    UHealthComponent* Health = NewObject<UHealthComponent>();
    TestNotNull(TEXT("Health component created"), Health);
    if (!Health)
    {
        return false;
    }

    // Explicitly initialize because NewObject<> does not run BeginPlay() outside a UWorld
    Health->InitializeHealth(100.f);

    // Act
    const float FirstApplied = Health->ApplyDamage(150.f, nullptr);
    const float SecondApplied = Health->ApplyDamage(25.f, nullptr);

    // Assert
    TestNearlyEqual(TEXT("Overkill hit clamps applied damage to max health"), FirstApplied, 100.f, 0.001f);
    TestEqual(TEXT("Health clamped at zero"), Health->GetHealth(), 0.f);
    TestTrue(TEXT("Component marked dead after lethal hit"), Health->IsDead());
    TestEqual(TEXT("Damage after death applies zero"), SecondApplied, 0.f);
    return true;
}

#endif // WITH_DEV_AUTOMATION_TESTS
```

## 2. Better Pattern: Extract Pure Rules Struct for Instant Testing

```cpp
// Source/MyGame/Public/Combat/DamageMath.h
#pragma once

#include "CoreMinimal.h"

struct MYGAME_API FDamageMath
{
    static float ComputeMitigatedDamage(float RawDamage, float Armor, float MinDamage = 1.f)
    {
        if (RawDamage <= 0.f)
        {
            return 0.f;
        }
        const float SafeArmor = FMath::Max(0.f, Armor);
        const float Mitigation = 100.f / (100.f + SafeArmor);
        return FMath::Max(MinDamage, RawDamage * Mitigation);
    }
};
```

```cpp
// Source/MyGame/Private/Tests/DamageMathTest.cpp
#include "Misc/AutomationTest.h"

#if WITH_DEV_AUTOMATION_TESTS

#include "Combat/DamageMath.h"

IMPLEMENT_SIMPLE_AUTOMATION_TEST(
    FDamageMathMitigationTest,
    "MyGame.Combat.DamageMath.AppliesArmorAndHandlesEdgeCases",
    EAutomationTestFlags::EditorContext | EAutomationTestFlags::ProductFilter
)

bool FDamageMathMitigationTest::RunTest(const FString& Parameters)
{
    TestEqual(TEXT("Zero damage returns zero"), FDamageMath::ComputeMitigatedDamage(0.f, 50.f), 0.f);
    TestEqual(TEXT("Negative damage returns zero"), FDamageMath::ComputeMitigatedDamage(-10.f, 50.f), 0.f);
    TestNearlyEqual(TEXT("100 armor halves 100 damage"), FDamageMath::ComputeMitigatedDamage(100.f, 100.f), 50.f, 0.001f);
    TestNearlyEqual(TEXT("Negative armor clamped to zero"), FDamageMath::ComputeMitigatedDamage(40.f, -50.f), 40.f, 0.001f);
    TestNearlyEqual(TEXT("Tiny hit obeys minimum damage floor"), FDamageMath::ComputeMitigatedDamage(1.f, 10000.f, 1.f), 1.f, 0.001f);
    return true;
}

#endif // WITH_DEV_AUTOMATION_TESTS
```

## 3. Data Validation Hook (`UPrimaryDataAsset::IsDataValid`)

In UE5, overriding `IsDataValid(class FDataValidationContext& Context)` inside `#if WITH_EDITOR` lets you catch broken designer data automatically on save and in CI (check UE 5.3+ `FDataValidationContext` signature in your engine headers — older 5.0–5.2 used `TArray<FText>& ValidationErrors`).
