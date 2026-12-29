---
name: game-production-planning
description: Use for milestones, backlogs, deadlines and risks. Use scope-and-vertical-slice for feature costing.
---

# Game Production Planning

Vision starts a game. **Production finishes it.**

## Standard milestones (each needs a testable exit gate)

1. **Prototype:** core verb & loop fun in greybox (fast, throwaway-friendly).
2. **Vertical slice:** one 5–10 min section at target quality, **packaged and playtested**.
3. **Alpha:** all core features & content playable end-to-end (rough art/polish OK).
4. **Beta:** content complete; focus shifts to bug fixing, balance, perf, accessibility, localization.
5. **Release Candidate:** blocker fixes only; store/platform checks & Shipping soak test.
6. **Post-launch:** hotfixes, telemetry review, roadmap.

## Planning method

1. **Reality check:** deadline, weekly hours, team skills (design / BP / C++ / art / audio), budget, target platforms.
2. **Backlog from design:** tasks tagged **S/M/L** and **Must / Should / Could / Won't**. Identify cross-discipline blockers (e.g., *C++ contract must land before designer/BP wiring*).
3. **1-week playable goals:** every week ends with something runnable and testable — not "70% done plumbing."
4. Estimate features and reserve contingency once with [scope-and-vertical-slice](../scope-and-vertical-slice/SKILL.md).
5. Compare actual time with estimates at the weekly review and update capacity.
6. **Pre-committed cut list:** write down what gets cut *in order* before crunch hits.
7. **Package regularly** (weekly from Vertical Slice onward) so build/cook surprises never ambush launch week.
8. **Live risk register:** technical unknowns, scope creep, asset bottlenecks, solo burnout, single-point-of-failure knowledge — each with a mitigation.

## Weekly review (15 minutes)

- What playable thing actually shipped this week?
- What slipped and why (estimate error, scope creep, blocker, bug)?
- **Fun check:** best 30 seconds and worst 30 seconds right now?
- Next week's top 3 playable outcomes?
- What should we **cut or defer** today?

## When overwhelmed or behind

Shrink the next target to **one vertical slice achievable in 1 day**. Cut scope before cutting health or quality of life. A tight, polished 20-minute game beats an abandoned 10-hour dream.

For launch promotion, budget time using [marketing milestones](references/marketing.md).

## Output format

```markdown
Milestone: ...   Target date: ...
This week (playable outcomes): 1) ...  2) ...  3) ...
Must backlog (with BP/C++ dependencies): ...
Cut list (in order): ...
Top risks & mitigations: ...
```
