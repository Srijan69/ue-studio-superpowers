# One guard, two implementations

The guard patrols, chases a visible player, searches their last visible position for three seconds and returns to patrol. Losing sight must stop tracking the live actor. Let AI Perception update the controller's target and last confirmed position. Preserve that position when clearing the target. Ignore stale loss events for other actors.

## Behavior Tree

Use a Blackboard with `TargetActor` (Object, Actor base) and `LastSeen` (Vector, initially unset). Run a Selector in priority order.

1. **Chase** — decorate with TargetActor Is Set and Observer Aborts Both. Move To TargetActor and engage while in range. Clear the target on lost sight or destruction so the branch aborts.
2. **Search** — decorate with LastSeen Is Set. Move To LastSeen, Wait 3 s, then Clear Blackboard Value for LastSeen. Handle unreachable positions with a fallback that clears the key on move failure. A newly set target interrupts the wait via the higher priority decorator.
3. **Patrol** — choose a reachable waypoint, Move To and briefly Wait. Retry with a new point after failure.

## StateTree

Use the AI schema supported by the project. Bind a controller or evaluator's visible target and last confirmed position. Select the first eligible child in order Chase, Search, Patrol. Use explicit transitions because entry conditions alone do not interrupt a running task.

- **Patrol** runs Move To a waypoint. Reselect on completion. On target acquired, transition to Chase.
- **Chase** moves to the bound actor and holds or attacks on arrival. On target loss enter Search if a last position exists, otherwise Patrol.
- **Search** has sequential children Move and Wait. Move success enters Wait for 3 s. Move failure or Wait completion clears the stale position and enters Patrol. Give reacquisition in either child priority over completion, cancel old movement on exit and transition to Chase.

Inspect the active branch and target in the debugger. Break sight behind cover, move unseen and confirm the guard searches the old position. Reappear during the wait, then test an unreachable destination and target destruction. Check for instant loops or a stuck move.
