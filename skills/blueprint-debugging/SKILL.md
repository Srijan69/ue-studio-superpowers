---
name: blueprint-debugging
description: Use for Blueprint runtime faults, Accessed None and execution order. Route native crashes to C++ diagnostics.
---

# Blueprint Debugging

Random graph tweaks waste hours and bury the real root cause.

## Iron law

**No fix without a confirmed root cause.**

## Debugging phases

1. **Reproduce.** Write down exact repeatable steps and note the environment (PIE, Standalone, Simulate, Multi-PIE, or Packaged build). If non-reproducible, gather diagnostics first — do not guess.
2. **Gather evidence.** Read the Output Log and Message Log (errors AND warnings). Use Blueprint breakpoints, Watch values, the Blueprint Debugger call stack, temporary Print String (tagged with `[DBG]`), `showdebug`, Visual Logger (`vislog`), debug line/sphere draws, and `stat` commands. Ask: *what changed since it last worked?*
3. **Form one hypothesis:** *"X happens because Y."* Write it down explicitly.
4. **Test with the smallest single-variable change.** If disproven, revert and form a new hypothesis. Never stack three speculative fixes.
5. **Fix at the root, verify the repro passes, write a regression check, and strip all `[DBG]` nodes.**

If three honest attempts fail, **stop**: the architecture, ownership model, or core assumption is likely wrong. Escalate and discuss with the user.

## Read evidence through MCP

Discover the available log and graph readers. Filter new Output Log entries to the failing PIE session and instance. Capture the first runtime error, asset path, graph and node. Read that graph and trace both the execution wire and the failing value back to its writer. Compare the writer and reader order on the same instance. If runtime values are unavailable, use the Blueprint debugger's instance filter, breakpoint and pin watch. Repeat the repro and check fresh log lines after the fix.

## Common UE5 Blueprint culprits (check early)

- **Accessed None / invalid ref:** unset variable, destroyed actor, `BeginPlay` execution order race, component/pawn not initialized yet.
- **Cast Failed:** wrong object type (`PlayerController` vs `Pawn`), pawn not possessed yet, Blueprint class reparented or replaced.
- **Wrong class active:** `GameMode`, `DefaultPawn`, or `HUD` overridden in World Settings vs Project Settings.
- **Input dead:** `IMC_` Mapping Context not added to `EnhancedInputLocalPlayerSubsystem`; Input Mode stuck in `UI Only`; a fullscreen widget consuming clicks (`Visible` instead of `Self Hit Test Invisible`); mapping priority conflict; unpossessed Pawn.
- **Overlap / trace silent:** collision preset mismatch, wrong object/trace channel, `Generate Overlap Events` disabled on *either* actor.
- **Timing bugs:** `Delay` inside loops/functions, latent actions cancelled on actor destroy, timer handles overwritten or never cleared, `BeginPlay` ordering assumptions.
- **Event Dispatcher silent:** never bound, bound *after* the event already fired (check `BeginPlay` order!), bound to wrong instance, or unbound early.
- **Array mutation bugs:** removing elements during a `For Each` loop (iterate backwards instead), modifying a copy returned by `Get (a copy)` instead of `Get (a ref)`.
- **Construction Script vs runtime:** editor-time reruns wiping runtime state, world-subsystem calls returning null in CDO/editor preview.
- **AI stuck:** missing/rebuilt NavMesh, agent radius mismatch, wrong AI Controller / Auto Possess AI setting, Blackboard key unset or wrong type.
- **Widget missing/unclickable:** never added to viewport, hidden/collapsed, wrong Z-order, DPI/anchor offscreen, `Visible` (or an ancestor panel set to `Visible`) blocking clicks instead of `Self Hit Test Invisible` / `Not Hit-Testable`, no focusable widget for gamepad.
- **AnimGraph / Montage:** notify never fires (montage blended out early or wrong AnimBP), slot node missing in AnimGraph, root motion disabled/conflicting.
- **Works in PIE, fails in packaged build:** soft-referenced assets missing from Cook list, editor-only nodes, disabled plugin, default map unset in Packaging Settings, `Developer`/editor-only module dependency.
- **Hybrid C++/BP mismatch:** C++ header changed and only Live Coded (broken pins, lost defaults, stale CDO), Blueprint not recompiled after C++ parent change, Core Redirect missing after rename.
- **Replication (MP):** running on client instead of server, missing `Replicated` flag, RPC called from non-owning client, `NetMulticast` used for persistent state.

## Report format

```markdown
Symptom: ...
Root cause: ... (evidence: log / breakpoint / callstack)
Fix: ...
How verified: ...
Regression check: ...
```

## Red flags

"Let me try adding a 0.1s Delay" · "Wrap everything in `Is Valid` so the warning stops" · "It's probably X" · fixing multiple nodes at once · leaving `[DBG]` Print Strings in committed assets.
