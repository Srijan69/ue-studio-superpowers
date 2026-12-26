# Engineering Trade-offs and Judgment Scenarios

Real game engineering lives in grey areas. Use these heuristics instead of dogmatic rules.

## 1. Refactor vs Rewrite vs Leave Alone

| Situation | Best call | Why |
|---|---|---|
| Messy code inside a system you rarely touch that works and has no bugs | **Leave alone** | Risk of introducing regressions outweighs aesthetic gain |
| Code slows down every feature in an active milestone | **Targeted refactor** | Fix the friction boundary behind clean tests/interfaces |
| Core assumption is fundamentally broken (e.g., single-player state baked in everywhere, now pivoting to dedicated server) | **Planned rewrite (strangler pattern)** | Replace one boundary at a time with feature parity checks; avoid "big bang" stop-the-world rewrites |
| Throwaway prototype became unreadable and now needs to ship | **Clean rebuild from validated spec** | You now know the *real* requirements; rebuilding cleanly is faster than untangling guesses |

## 2. When to abstract (Rule of Three)

- **1st use:** write it directly and clearly.
- **2nd use:** tolerate small duplication or extract a tiny helper *only* if the contract is obviously identical.
- **3rd use:** now you see what actually varies vs what stays fixed — extract the component, interface, or C++ base class cleanly.
- *Exception:* if a system already has a well-known stable UE boundary (e.g., `Saveable`, `Interactable`, `HealthComponent`, `Subsystem`), start with that clean contract on day one.

## 3. Concrete triggers to migrate logic from Blueprint → C++

Move **just the bottleneck or fragile core** (not the whole asset):
1. Profiler shows Blueprint VM time dominates Frame/Game thread (`stat game`, Unreal Insights CPU/Script trace).
2. Graph exceeds ~150–200 nodes or becomes impossible to code-review / diff in Git.
3. Multiple devs keep causing binary merge conflicts on the same logic Blueprint.
4. You need deterministic automated unit tests (CI headless) on core math/rules.
5. You need GC/pointer control, custom containers (`TMap`/`TSet` algorithms), async threading, or low-level engine hooks.
6. You need fine-grained multiplayer replication, custom `NetSerialize`, or GAS `ExecCalc`/prediction.

## 4. Technical debt ledger entry (keep it visible, 3 lines)

```
Debt: [what shortcut was taken & where]
Why now: [milestone/playtest deadline it served]
Payback trigger: [exact condition when we fix it, + rough cost S/M/L]
```

Example:
```
Debt: Spawned projectiles aren't pooled yet (BP_WeaponBase fires SpawnActor per shot).
Why now: Friday combat feel playtest; max 15 projectiles alive.
Payback trigger: Rapid-fire SMG/shotgun weapons OR Insights shows SpawnActor spikes > 0.5 ms (Cost: M).
```

## 5. Code & Blueprint review tone

- **Avoid:** "Why did you put this on Tick? This is terrible."
- **Better:** "Running `LineTraceSingle` on Tick for all 40 pickups could spike Game thread when scaled up. Can we trigger it from the player's interaction overlap or a 0.1s timer instead? (Blocking if pickup count > 50, otherwise follow-up.)"
- **Avoid:** "You should rewrite this entire class in C++."
- **Better:** "The animation/VFX wiring here is great in BP and fast for iteration. Only `CalculateDamageSpread` has complex math + unit-test needs — let's move that single function to a `UBlueprintFunctionLibrary` in C++ and keep the rest in BP."
