---
name: game-brainstorming
description: Use before building anything new in a UE5 project, including games, mechanics, systems, levels, enemies, Blueprints, or C++ features. Turns a rough idea into an approved design (including BP vs C++ vs Data split) before any asset or code is created.
---

# Game Brainstorming

Turn ideas into clear, scoped designs through conversation — the way a veteran designer and lead engineer pressure-test an idea together before touching the repo or editor.

<HARD-GATE>
Do NOT create assets, write C++ classes, build Blueprints, place actors, or edit the project until you have presented a design and the user has approved it. Even a "simple" feature hides assumptions (multiplayer? BP vs C++? save state? edge cases?) that cause huge rework. A small feature only needs a few sentences — keep it short, not absent.
</HARD-GATE>

## Checklist (do in order)

1. **Explore context (read-only).** Inspect the project first: engine version, Blueprint-only vs C++/hybrid (`Source/` folder), enabled plugins (Enhanced Input, GAS, Common UI, StateTree, Niagara), existing maps, relevant classes/Blueprints, naming conventions, and source control state.
2. **Ask clarifying questions, one at a time.** Prefer concise multiple choice. Ask only what actually changes the design:
   - Player fantasy / emotional target & core verbs
   - Genre, camera/perspective, session length, target platform
   - **Single-player or multiplayer** (replication reshapes everything — settle on day one)
   - **Implementation mode:** Blueprint-only, C++-heavy, or Hybrid BP+C++ (and whether they want fast greybox prototype or production foundation)
   - Solo vs team, deadline/time budget, asset situation
3. **Propose 2–3 approaches** with honest trade-offs: cheapest playable version, balanced recommendation, and ambitious version. Lead with your recommendation and include real build cost and BP/C++/Data split.
4. **Present the design in short sections** scaled to the task: player experience (MDA: feeling → dynamic → rule), rules & edge cases, controls/feedback, BP vs C++ vs Data split, failure states, how to verify/playtest, and explicit **out of scope**. Confirm alignment.
5. **Write the design** to `Docs/designs/YYYY-MM-DD-<topic>.md` using `game-design-docs` templates (include a lite TDD section if C++/hybrid or multiplayer).
6. **Self-review:** no `TBD`/placeholders, no contradictions, pillars sharpened (use `game-designer-mindset`), scope matches time budget, every rule is testable.
7. **Wait for user approval** on the written design; revise if needed.
8. **Hand off:** `scope-and-vertical-slice` → `ue-cpp-bp-integration` (if C++/hybrid) → `ue-writing-plans`.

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
