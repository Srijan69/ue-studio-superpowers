---
name: gameplay-ai-design
description: Use when designing, implementing, or debugging enemy AI, NPCs, companions, or autonomous agents in Unreal Engine 5 — including FSMs, Behavior Trees, Blackboards, EQS, StateTree, AI Perception, navigation, aggro fairness, and hybrid C++/BP AI tasks.
---

# Gameplay AI Design

Game AI exists to create **fun, readable, fair challenges** — not to outsmart the player in opaque ways.

## Process

1. **Define the combat/gameplay role:** what interesting decision does this AI force? (flank, dodge, interrupt, prioritize, hold cover?)
2. **Design states clearly:** idle → notice/alert → engage/approach → telegraph → attack → recover → reposition/flee (`game-design-docs` enemy spec).
3. **Pick the simplest tool that fits:**
   - 3–5 simple states → focused enum state machine (BP or C++ component).
   - Classic priority/reactive AI with services & decorators → **Behavior Tree + Blackboard (+ EQS)**.
   - Structured state transitions with clean data evaluators → **StateTree** (verify enabled plugins & UE 5.x maturity in this project).
   - **Hybrid C++/BP rule:** put heavy positioning math, custom `UBTTaskNode`/StateTree evaluators, perception filtering, and the **Aggro Token Subsystem** (`UWorldSubsystem`) in C++; keep high-level tree wiring and unique visual reactions in Blueprint/Assets.
4. **Perception:** AI Perception (`Sight`, `Hearing`, `Damage`) with realistic cones, decay, and human-like **reaction delays** (0.2–0.6 s) so stealth/peeking feels fair.
5. **Navigation:** verified NavMesh bounds, correct agent radius/height, Nav Modifiers/Filters, Nav Link Proxies for jumps/drops.

## Fairness & readability rules

- **Clear telegraphs:** windup long enough to read visually *and* audibly before active damage frames.
- **Aggro tokens / attack slots:** coordinate enemies via a central token manager so only 1–3 attack simultaneously instead of dogpiling off-screen.
- **Off-screen attacks:** never launch silent instant hits from behind the camera — delay, reposition, or play a crisp directional audio warning.
- **Counterplay & recovery:** every dangerous attack has a legible evade/block/interrupt and a punish window.
- **Predictable first, surprising later:** teach an enemy's pattern before adding feints or variants.
- **Tune through Data Assets:** reaction time, speed, aggro cost, telegraph windows, HP/damage live in data, not hidden nodes.

## Debugging AI in UE5

- Gameplay Debugger (`'` key during PIE) — live BT, Blackboard, Perception, EQS, NavMesh.
- `showdebug AI` and **Visual Logger (`vislog`)** to trace exact frame-by-frame decisions.
- Draw debug spheres/cones for sightlines, target locations, and attack arcs.

## Common AI bugs

- Missing NavMesh or agent radius mismatch (`NavAgentProps`).
- `AIControllerClass` unset or `Auto Possess AI` not set to *Placed in World or Spawned*.
- Blackboard key typo, wrong key type, or never initialized before BT starts.
- Missing `UAIPerceptionStimuliSourceComponent` on non-pawn sources or Hearing stimuli (note: `APawn`s can auto-register for Sight via `bAutoRegisterAllPawnsAsSourcesForSense` in config).
- `MoveTo` aborted repeatedly by higher-priority decorator observer aborts.
- Movement mode stuck off `Walking`, or AnimBP not reading velocity cleanly.
