---
name: game-brainstorming
description: Use for new UE5 mechanics and unresolved design choices. Skip bug fixes and approved implementation.
---

# Game Brainstorming

## Choose the path

- **Bug or approved plan** — go straight to diagnosis or execution. A fix that restores intended behavior needs no new design approval.
- **Small, isolated feature** — describe the rule, owner, feedback and one test in a few sentences in chat. Ask once for approval, then implement. Skip the design file and the checklist below.
- **New system or consequential choice** — use the checklist below. Agree on the design before writing implementation code or creating gameplay assets. Reuse existing approval unless the scope changes.

## Larger designs

1. **Explore context (read-only).** Inspect the project first: engine version, Blueprint-only vs C++/hybrid (`Source/` folder), enabled plugins (Enhanced Input, GAS, Common UI, StateTree, Niagara), existing maps, relevant classes/Blueprints, naming conventions, and source control state.
2. **Ask clarifying questions, one at a time.** Prefer concise multiple choice. Ask only what actually changes the design:
   - Player fantasy / emotional target & core verbs
   - Genre, camera/perspective, session length, target platform
   - **Single-player or multiplayer** (replication reshapes everything — settle on day one)
   - **Implementation mode:** Blueprint-only, C++-heavy, or Hybrid BP+C++ (and whether they want fast greybox prototype or production foundation)
   - Solo vs team, deadline/time budget, asset situation
3. **Propose 2–3 approaches** with honest trade-offs: cheapest playable version, balanced recommendation, and ambitious version. Lead with your recommendation and include real build cost and BP/C++/Data split.
4. **Present the design in short sections** scaled to the task: player experience (MDA: feeling → dynamic → rule), rules & edge cases, controls and feedback (for timed actions include windup, active window, recovery and input buffering), BP vs C++ vs Data split, failure states, how to verify/playtest, and explicit **out of scope**. Highlight unresolved trade-offs.
5. **Write the design** to `Docs/designs/YYYY-MM-DD-<topic>.md` using `game-design-docs` templates (include a lite TDD section if C++/hybrid or multiplayer).
6. **Self-review:** no `TBD`/placeholders, no contradictions, pillars sharpened (use `game-designer-mindset`), scope matches time budget, every rule is testable.
7. **Wait for user approval** on the written design; revise if needed.
8. **Hand off** to planning or implementation as requested.

## Principles

- **One question per message.** Don't interrogate.
- **Emotion and verb first.** Ask what the player feels and does moment to moment before talking systems.
- **YAGNI ruthlessly.** Every extra feature multiplies UI, audio, VFX, test, save, and bug cost.
- **Decompose big requests.** If a request spans independent systems (combat + inventory + crafting + co-op), design one at a time in dependency order.
- **Be honest about cost.** If an idea is a 6-month feature for a 2-week goal, say so kindly and pitch the sharp cut-down version.

## Red flags

| Thought | Reality |
|---|---|
| "I'll just drop in a quick C++ class/Blueprint" | Only after intent and ownership are agreed, and isolated if experimental. |
| "They gave detailed requirements" | Details often omit multiplayer, ownership, BP/C++ boundary, and scope. Confirm. |
| "Let's ask 8 questions at once" | One high-leverage question at a time gets better answers. |
| "Adding a minimap/feature will fix it" | Check `game-designer-mindset` — solve the root problem first. |
