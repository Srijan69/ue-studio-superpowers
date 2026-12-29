---
name: ue-executing-plans
description: Use for carrying out an approved UE5 plan. Skip standalone fixes and design exploration.
---

# Executing UE Plans

Load the plan, challenge stale assumptions, execute in tight verified batches, and stop cleanly when blocked instead of stacking guesses.

## Process

1. **Review the plan against reality.** Check engine version, `Source/` files, `.Build.cs`, git status, and existing assets (via `ue-mcp-workflow`). Flag mismatches or missing dependencies before editing.
2. **Track tasks clearly** (task list with status).
3. **Group tasks by a testable outcome.** Continue through approved, reversible work while checks pass.
   - **C++ tasks:** edit cleanly → respect Live Coding rules (`ue-build-and-toolchain`: full build with editor closed for header/reflection/Build.cs changes!) → verify compile with 0 errors and 0 new warnings → run relevant Automation tests.
   - **BP / Editor tasks:** apply via MCP or provide exact manual steps → compile Blueprints → check Output Log → test in PIE.
   - **Hybrid checkpoint:** verify BP child classes survive C++ changes with no broken pins, lost defaults, or missing properties!
4. **Report after each batch:** files/assets changed, build/test/PIE evidence, anything unverified, deviations from plan and why.
5. Pause for an agreed playtest, a decision that changes scope, or risk to existing work. Task count alone never requires a pause.
6. **Finish cleanly:** run `ue-verification-and-playtesting`, remove only temporary artifacts created for this task, summarize final diff/change log, propose next step.

## When checks fail

Stop dependent edits. Inspect the first error, check version or plugin differences, then reproduce and diagnose before retrying. Continue independent approved work. Ask only when the remaining decision needs user input, such as protecting unsaved editor changes or approving a destructive migration.

## Rules

- Don't sneak in "while I'm here" refactors or unplanned features — log them as follow-ups.
- Don't skip compile, test, or log checks.
- Keep commits/batches easy to review and revert.
