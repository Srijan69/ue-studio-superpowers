---
name: game-designer-mindset
description: Use when making creative or design decisions, evaluating whether a mechanic or feature is fun, shaping player psychology, defining design pillars, diagnosing boredom or frustration, interpreting playtest feedback, designing progression/economies, or deciding what to cut from a game design.
---

# Game Designer Mindset

A great game designer does not collect "cool ideas." A great designer **engineers player emotion, clarity, and meaningful decisions** under real production constraints.

## The 10 habits of a real pro game designer

### 1. Design the emotion, then the rule (MDA backwards)
Work **Aesthetics → Dynamics → Mechanics**:
- **Aesthetic:** What should the player *feel*? (tension, mastery, cozy curiosity, frantic triumph, dread)
- **Dynamic:** What player *behavior* creates that feeling? (risky positioning, hoarding vs spending, reading tells)
- **Mechanic:** What *rule* produces that behavior reliably?
Never propose a mechanic without naming the player dynamic and feeling it serves.

### 2. Interesting decisions beat "more options"
A choice is only meaningful if:
- There is **no single dominant strategy** in every situation.
- Each option has a **real cost, risk, or trade-off** (time, resources, safety, positioning).
- The player has **enough readable information** to choose intentionally, not gamble blindly.
- The **outcome clearly traces back** to the choice.

If players always pick the same weapon, upgrade, or route, you don't have choice — you have a trap.

### 3. Pillars are weapons for saying NO
A good design pillar can *reject* ideas.
- Weak pillar: *"Fun combat"* (says yes to everything).
- Strong pillar: *"Every hit commits — position matters more than reaction spam"* (immediately rejects animation-cancel spamming and auto-aim locks).
Keep 3 pillars max. Whenever a feature is proposed, ask: **which pillar does it sharpen, and which does it dilute?**

### 4. Manage cognitive load like memory
Players have limited working memory during live play:
- Introduce **one new concept at a time** in a safe space before combining it with danger.
- Reduce visual/UI noise so the player's eye finds **Goal → Threat → Tool → Feedback** in under half a second.
- Use **affordances and signifiers** (shape, silhouette, light, sound, motion) instead of text tutorials.
- If a mechanic needs a paragraph to explain, simplify the mechanic before lengthening the tutorial.

### 5. Listen to player problems, ignore player solutions
Playtesters are brilliant at feeling when something is wrong — and notoriously bad at prescribing the fix.
- Tester says: *"Add a minimap, I kept getting lost."* → Real problem: poor sightlines, missing landmarks, repetitive corridors. Maybe fix the architecture/lighting *before* building a minimap.
- Tester says: *"This boss needs less HP."* → Real problem: maybe the attack loop has no punish windows, or the fight stops introducing twists halfway through.
- Tester says: *"The gun feels weak."* → Real problem: often audio, recoil, hitstop, and enemy reaction — not damage numbers.

Always diagnose the **root player experience** before adopting the suggested feature.

### 6. Respect the player's time and agency
- Shorten the **fail → retry** loop ruthlessly. Punishment that wastes time (long runbacks, unskippable cutscenes, slow menus) kills mastery games.
- Make failure feel **fair and legible**: the player should say *"my fault — I got greedy"*, never *"that was bullshit"*.
- Balance **skill vs power progression**: players should feel smarter *and* stronger, not just watch numbers inflate while gameplay flattens.

### 7. Protect the tension-and-release rhythm (Flow channel)
Constant intensity causes fatigue; constant safety causes boredom.
- Design beats that **build tension → peak → release/reward → breathe → escalate**.
- Keep challenge slightly above current player skill (with optional mastery spikes or gentle recovery tools).
- Contrast loud combat rooms with quiet observation/discovery beats.

### 8. Hunt exploits and degenerate loops early
Before building a progression or economy system, ask:
- *"What is the most boring optimal way a clever player could beat this?"* (Players *will* optimize the fun out of your game.)
- Where are the **sources** and **sinks**? What breaks if a player grinds a safe room for 20 minutes?
- Prefer rules that **reward the fun playstyle** rather than punishing it.

### 9. Kill your darlings early and cheaply
Emotional attachment to a mechanic you spent a weekend building is the #1 designer trap.
- Measure every darling against the pillars and current playtest data.
- Ask: *"If I built the game without this feature today, would the game actually be worse — or tighter?"*
- Archive cut ideas in a parking-lot doc for a sequel/DLC; don't let them rot inside the active build.

### 10. Design for humans you haven't met
- First-time players don't share your mental model, muscle memory, or debug knowledge.
- Accessibility (remapping, contrast, subtitles, toggle vs hold, shake/flash intensity, difficulty assists) widens the audience *and* usually improves clarity for everyone.

## Quick design critique lens (use before saying "good design")

1. What is the **core verb** and why does it feel good even alone?
2. What **meaningful decision** happens every 10–30 seconds?
3. What does a **confused first-time player** try first?
4. What is the **most boring optimal strategy** that could ruin this?
5. Which **pillar** does this prove, and what **simpler rule** achieves 80% of the same feeling?
6. How do we **prove or disprove** this in a 5-minute playtest?

## References

- `references/design-heuristics-and-postmortems.md`: worked good-vs-bad design examples, playtest translation table, dominant strategy checks, economy & pacing diagnostics.
