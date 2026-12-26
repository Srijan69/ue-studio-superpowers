---
name: ue-executing-plans
description: Use when executing a written UE5 implementation plan across Blueprints (via MCP or manual steps) and/or C++ source code, in small verified batches with checkpoints.
---

# Executing UE Plans

Load the plan, challenge stale assumptions, execute in tight verified batches, and stop cleanly when blocked instead of stacking guesses.

## Process

1. **Review the plan against reality.** Check engine version, `Source/` files, `.Build.cs`, git status, and existing assets (via `ue-mcp-workflow`). Flag mismatches or missing dependencies before editing.
2. **Track tasks clearly** (task list with status).
3. **Execute in small batches (default: 3 tasks).**
   - **C++ tasks:** edit cleanly → respect Live Coding rules (`ue-build-and-toolchain`: full build with editor closed for header/reflection/Build.cs changes!) → verify compile with 0 errors and 0 new warnings → run relevant Automation tests.
   - **BP / Editor tasks:** apply via MCP or provide exact manual steps → compile Blueprints → check Output Log → test in PIE.
   - **Hybrid checkpoint:** verify BP child classes survive C++ changes with no broken pins, lost defaults, or missing properties!
4. **Report after each batch:** files/assets changed, build/test/PIE evidence, anything unverified, deviations from plan and why.
5. **Wait for feedback** at checkpoints (playtest feel, approval).
6. **Finish cleanly:** run `ue-verification-and-playtesting`, remove temp debug code and `/Game/Sandbox` leftovers, summarize final diff/change log, propose next step.

## Stop and ask immediately when

- A dependency, plugin, or engine API differs from the plan.
- Two honest fix attempts fail (switch to `blueprint-debugging` or `ue-cpp-debugging-and-diagnostics`).
- A destructive action is needed (delete/rename reflected types without Core Redirects, overwrite finished levels/BPs, change Project Settings).
- You need to kill/restart a running editor for a full C++ rebuild and the user may have unsaved assets.
- You catch yourself guessing.

## Rules

- Don't sneak in "while I'm here" refactors or unplanned features — log them as follow-ups.
- Don't skip compile, test, or log checks.
- Keep commits/batches easy to review and revert.
