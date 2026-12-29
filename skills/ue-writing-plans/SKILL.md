---
name: ue-writing-plans
description: Use for turning an agreed design into UE5 implementation steps. Skip direct edits and plan execution.
---

# Writing UE Implementation Plans

Write the plan so an engineer who knows UE5 — but zero project history — can execute every step without guessing. Small tasks, explicit contracts, playable ASAP, frequent verification.

Save to `Docs/plans/YYYY-MM-DD-<feature>.md`.

## Plan header

```markdown
# <Feature> Implementation Plan
Goal: one sentence
Design / TDD: Docs/designs/...
Architecture & BP/C++ Split: 2-4 sentences (what lives in C++, BP, Data, and why)
Engine / Plugins / Modules: e.g., UE 5.x, Module MyGame, EnhancedInput, GameplayTags
Files & Assets: full Source/... paths and /Game/... paths with parent classes
Test Strategy: Automation tests + PIE / Net PIE checks
Risks & Mitigations: (e.g., Live Coding header change, replication ownership, hard ref)
```

## Task sizing & ordering

- Each task: **2–15 minutes**, one logical change, ends with an explicit verification command or PIE check.
- Dependency order: **pure data/contracts → C++ core & tests → BP/Data composition → input/UI/feedback → playable checkpoint → polish/cleanup**.
- Note clearly when a C++ task **changes headers/UCLASS/UPROPERTY layout** (requires closing editor + full build, NOT Live Coding).

The sprint example below is **single-player**. In multiplayer, route intent through an owned character, validate sprint eligibility on the server and account for Character Movement prediction and correction. See [replication](../ue-multiplayer-and-replication/SKILL.md).

## Blueprint task template

```markdown
### Task N (BP): <name>
Create/Modify: /Game/MyGame/Characters/BP_Player (Parent: AMyCharacter)
Variables: bIsSprinting (bool, false, Category: Movement); SprintSpeed (float, 700, EditDefaultsOnly)
Graph / Wiring:
  IA_Sprint (Started)   -> Set bIsSprinting=true  -> Set MaxWalkSpeed = SprintSpeed
  IA_Sprint (Completed) -> Set bIsSprinting=false -> Set MaxWalkSpeed = WalkSpeed
Input: add IA_Sprint to IMC_Default (Left Shift / Gamepad L3)
Verify: BP compiles (0 errors, 0 new warnings); PIE: hold Shift speeds up, release restores WalkSpeed; Output Log clean.
```

## C++ task template

```markdown
### Task N (C++): <name>
Module / Files:
  Source/MyGame/Public/Combat/HealthComponent.h
  Source/MyGame/Private/Combat/HealthComponent.cpp
Build.cs deps (if new): GameplayTags
Header / Reflection:
  UCLASS(ClassGroup=(Combat), meta=(BlueprintSpawnableComponent))
  UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Health", meta=(ClampMin="1.0", AllowPrivateAccess="true")) float MaxHealth = 100.f;
  UFUNCTION(BlueprintCallable, Category="Health") float ApplyDamage(float Amount, AActor* InstigatorActor);
  UPROPERTY(BlueprintAssignable, Category="Health") FOnHealthChangedSignature OnHealthChanged;
Editor Restart Required: Yes (new UCLASS/UPROPERTY)
Implementation notes: clamp [0, MaxHealth], broadcast only on change, handle dead idempotency, validate Amount >= 0.
Verify: Build MyGameEditor succeeds (0 errors, 0 new warnings); Automation test `MyGame.Combat.Health.*` passes.
```

## Checkpoint tasks

Include explicit playable/review checkpoints:
- After the core loop is testable in greybox/PIE.
- After BP↔C++ contract compiles and a child BP successfully uses it.
- Before starting art/polish work.

## Never include

`TBD`, "add error handling", "write unit tests later", "similar to Task 3" (spell out the difference), mixing header changes with Live Coding instructions, or steps with zero verification.

## Self-review before handoff

- Every design requirement maps to a task?
- Every C++ header/UPROPERTY change flags full rebuild vs Live Coding?
- Single source of truth and failure modes covered?
- Playable within the first few tasks?
Hand off to `ue-executing-plans`.
