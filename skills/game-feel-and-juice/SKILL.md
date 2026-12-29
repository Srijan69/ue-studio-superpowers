---
name: game-feel-and-juice
description: Use for movement response, camera comfort and impact feedback. Diagnose input failures separately.
---

# Game Feel and Juice

Feel is the player's moment-to-moment experience of response. **Fix responsiveness first; juice never saves sluggish controls.**

## Order of work

1. **Responsiveness:** input latency, acceleration/deceleration, turn rate, gravity/jump arc, camera lag, cancel/buffer windows.
2. **Readability:** can the player instantly tell what hit, what hurt, and where momentum went?
3. **Feedback layers:** animation → camera → VFX → audio → UI → time manipulation (hit-stop).
4. **Subtle variation:** randomize pitch, scale, rotation, and sound layers so repetition feels alive instead of robotic.
5. **Accessibility toggles:** allow scaling/disabling camera shake, screen flashes, and motion blur.

## Five-stage action anatomy

| Stage | Purpose | Examples |
|---|---|---|
| Anticipation | Prepare the eye & mind | Windup pose, pull-back, charge pitch rising |
| Action | Deliver the verb cleanly | Fast snap pose, strong silhouette, swoosh SFX |
| Impact | Sell contact & weight | Hit-stop, decaying camera shake, hit flash, sparks, layered crunch SFX |
| Reaction | Show consequence | Target flinch/knockback, stagger bar, directional damage cue |
| Recovery | Restore control gracefully | Settle pose, camera ease-out, UI settle |

## Starting points by genre

| Genre | Experiment | Observe in playtest |
|---|---|---|
| Precision platformer | Coyote time 80–120 ms and jump buffer 100–150 ms | Count missed edge jumps and unintended repeat jumps. Tune separately. |
| Single-player melee action | Hit-stop 30–80 ms on a confirmed hit with a short directional shake | Can players identify contact and still time the next input? |
| First-person action | Ease sprint FOV up by 3–8 degrees | Check comfort and aiming stability. Offer a zero setting. |
| Menu-heavy strategy | Acknowledge input immediately and finish short feedback within 200 ms | Check whether players repeat commands because they missed confirmation. |

Playtest before adopting any value. Vary one parameter at a time, compare against the original on target devices and record the result. Keep shake and flash optional.

## UE5 implementation notes (BP & C++)

- Keep feel numbers exposed in a Data Asset / categorized `UPROPERTY(EditDefaultsOnly)` so you can tune live in PIE without recompiling.
- **Blueprint:** Timelines/curves for easing, Camera Shake assets, Anim Notifies for synced SFX/VFX, MetaSounds/Sound Cues with random pitch/volume, Force Feedback assets.
- **C++:** `FTimerHandle` for hit-stop / coyote / buffer timers (never block threads!), `UCameraModifier` for procedural FOV/offset kicks, `CustomTimeDilation` on actors (safer than global time dilation in multiplayer/UI!).
- Always avoid hit-stop mutating global time dilation in networked games — fake it locally via anim montage pause or local mesh/target dilation.

## Rules

- **Juice serves clarity.** If sparks or shake hide enemy telegraphs, dial them down.
- Every meaningful player action deserves audio feedback (even placeholder SFX).
- Test feel with **both keyboard/mouse and controller** — deadzones and camera sensitivity feel wildly different.
- Don't spend a week juicing a mechanic that hasn't passed a greybox fun check.
