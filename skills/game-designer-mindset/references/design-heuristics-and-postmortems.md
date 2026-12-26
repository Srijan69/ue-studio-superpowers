# Design Heuristics and Worked Examples

Use these lenses when evaluating designs, interpreting playtests, or explaining design trade-offs.

## 1. Translating playtester feedback (symptom → root problem → design options)

| What the player says | Likely root problem | Wrong knee-jerk fix | Better diagnostic / fix options |
|---|---|---|---|
| "I got lost, add a minimap." | Weak spatial hierarchy, symmetrical rooms, missing landmarks or lighting cues | Build a whole minimap + fog-of-war system | Add a tall landmark ("weenie"), leading lines, doorway framing light, asymmetric room silhouettes; test again |
| "This enemy is a bullet sponge." | Boring fight rhythm, unclear weakspot, low stagger feedback, poor punish cadence | Cut HP in half blindly | Add stagger break, weakspot multiplier, escalating phase twist, punchier hit reaction & sound |
| "Combat feels unfair / I got hit out of nowhere." | Missing telegraph, off-screen attacks without audio cue, bad camera angle, zero i-frames/buffer | Nerf enemy damage to trivial levels | Enforce aggro tokens, add directional threat cue + windup silhouette + audio tell, check camera FOV |
| "The tutorial is confusing." | Too many concepts at once or text-dump onboarding | Write a longer, bolder tooltip | Isolate one verb in a safe room, require doing it once to progress, remove 80% of the words |
| "The loot feels boring." | Upgrades are flat `%` stat bumps that don't change how you play | Add 100 more item tiers | Create sidegrades and synergies that unlock new decisions or risk-reward loops |
| "I feel forced to spam one move." | Dominant strategy: lowest risk and highest reward | Hard-ban or nerf the move to dust | Raise risk/recovery on spam, reward varied combos/positioning, design enemies that counter single-move habits |
| "The game feels slow." | Too much downtime between decisions, slow transitions, bloated runbacks | Crank move speed by +50% | Trim dead corridors, speed up retry/menus, add instant restart, tighten input response |

## 2. Meaningful choice test (checklist)

Ask for any mechanic, weapon, skill tree node, or tactical situation:
1. Are there at least **two viable answers** in a typical moment?
2. Does choosing A **genuinely cost** B (cooldown, ammo, stamina, positioning, exposure, economy)?
3. Can the player **predict the trade-off** *before* committing?
4. Do different game states flip which choice is best? (e.g., narrow hall vs open arena, armored vs fast enemy)

If the answer to any item is "no", sharpen the trade-off or merge the redundant options.

## 3. "Players optimize the fun out of games" — common degenerate loops

- **Safe-spot cheesing:** AI stops chasing at a doorway, player pokes safely for 4 minutes. *Fix:* AI repositions/uses ranged pressure/resets health cleanly, or shorten engagement arena.
- **Infinite economy grind:** repeatable low-risk reward has no cap/sink. *Fix:* tie rewards to meaningful risk/progression milestones, add compelling sinks, or cap repeat farming.
- **Pause-scumming / inventory-spam:** instant zero-cost healing mid-fight removes tension. *Fix:* heal takes animation commitment, limited charges that refill at checkpoints, or brief vulnerability.
- **Stalling for cooldowns:** optimal play is running in circles waiting for the ultimate. *Fix:* recharge abilities via aggressive engagement (hits, parries, pickups) instead of passive wall-clock time.

## 4. Pillar stress test

Write each pillar as an **exclusive trade-off statement**:
- Format: *"We value **[A]** over **[B]**, which means we will say NO to **[C]**."*
- Example 1: *"We value **deliberate tactical commitment** over **instant reactive freedom**, which means we say NO to mid-swing dodge cancels."*
- Example 2: *"We value **15-minute replayable runs** over **sprawling narrative continuity**, which means we say NO to multi-page lore dialogues mid-run."*

## 5. Cognitive load budget during play

At any moment in action, the player's brain juggles:
1. Where am I / where should I go?
2. What is trying to hurt me *right now*?
3. What resource/cooldown limits my next action?
4. Did my last action succeed?

Every extra meter, debuff icon, combo timer, or rule steals bandwidth from those 4 questions. Earn every HUD element.
