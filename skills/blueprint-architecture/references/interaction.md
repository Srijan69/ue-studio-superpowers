# Single-player interaction from input to feedback

Build one usable door and a locked door with the same player graph.

1. **Contract.** Define `BPI_Interactable` with `GetInteraction(Interactor: Actor) → Prompt: Text, CanUse: Bool` and `Interact(Interactor: Actor) → Accepted: Bool`. Keep the query side-effect free.
2. **Ownership.** Put `BPC_Interactor` on `BP_Player`. Add `IA_Interact` to the local player's active mapping context. Route **Started** to `TryInteract` once per press. The component owns `FocusedActor` and an editable `ReachCm` (start at 200).
3. **Target.** In `FindTarget`, line trace from the camera to camera location + forward vector × reach. Ignore the owner. Require a blocking hit, distance from the pawn within reach and **Does Implement Interface**. Ensure the door and intervening walls block the trace channel. Return None on a miss.
4. **Prompt.** While locally controlled, refresh focus on a short timer. Query the target via the interface message with the owning pawn. Dispatch `OnPromptChanged(Text, CanUse)` when the target or result changes. Clear on miss or destruction. The HUD binds once, displays the prompt and unbinds on teardown. Clear the timer on EndPlay.
5. **Commit.** On press, trace again and require the same valid target. Recheck `CanUse` and send `Interact (Message)`. In `BP_Door`, reject locked or moving states even if the previous query allowed use. Set `Moving` before starting the door timeline, play the sound once and return true. On timeline completion set the endpoint state and clear `Moving`. Refresh the prompt after an attempt. Keep latent animation in the event graph.
6. **Verify.** Compile both Blueprints. Try a miss, a wall, a locked door, opening once while holding input, rapid presses during motion, leaving range and destroying the focused door. Check one transition per accepted press and no stale prompt or Accessed None. For networking, route intent through an owned pawn and repeat validation on the server.
