---
name: ue-verification-and-playtesting
description: Use before claiming any UE5 Blueprint, C++, level, UI, AI, multiplayer, or performance work is complete, fixed, working, or ready — and when planning or executing playtests. Requires fresh evidence from this session.
---

# Verification and Playtesting

Saying "it works" without checking it with fresh evidence breaks trust and hides compounding bugs.

## Iron law

**No completion claim without fresh evidence gathered in this session.**

## Gate (before saying "done", "fixed", "works", "ready")

1. Identify the exact evidence that proves the claim.
2. Run it now (build, test runner, BP compile, log read, PIE, Net PIE, profiler, or packaged build).
3. Inspect the actual output/exit code/warnings — don't skim.
4. Only then state the claim, citing the evidence.

If the environment lacks Unreal Editor, compiler, or PIE access, say **"unverified"** explicitly and provide exact build/test/PIE commands for the user. Never write "should compile", "should work", or "looks fine".

## Evidence matrix

| Claim | Required fresh evidence |
|---|---|
| C++ compiles cleanly | UBT build log: exit 0, 0 errors, 0 new warnings |
| Reflected C++ change safe for BP | Full rebuild (not just Live Coding) + affected BPs opened & compiled with no broken pins/lost defaults |
| C++ logic correct | Relevant Automation/Functional test run output showing pass count |
| Blueprint is correct | BP compiles with 0 errors, 0 new warnings |
| Feature works | PIE run with exact steps and observed outcome |
| Bug fixed | Original repro passes + regression test/check passes |
| No runtime errors | Output Log read *after* the test run (no new Accessed None, ensures, warnings) |
| Multiplayer OK | Multi-client PIE (Dedicated or Listen + Client) with Net Emulation checked |
| Performance OK | `stat unit` / Insights / `ProfileGPU` numbers vs budget |
| Save/load OK | Save → quit → relaunch → load → compare state (including old version migration if changed) |
| Build OK | Packaged build (Dev/Shipping) launched and smoke-tested |

## Test matrix (pick what applies)

Happy path · boundary/zero/max/null inputs · rapid spam / simultaneous input · death/fail/retry · pause/resume · level transition · controller + keyboard/mouse · late join / client disconnect / high ping (MP) · low FPS · cold first-time player.

## Running a real playtest

1. **Script 2–3 concrete tasks** with zero hints.
2. **Observe silently first:** where do players hesitate, miss signifiers, get stuck, die unfairly, or spam one dominant move?
3. **Measure:** completion time, deaths/retries per area, confusion points, quit points.
4. **Debrief:** *"What did you think your goal was? What felt confusing or unfair? What was your favorite moment?"*
5. **Diagnose root problem** (`game-designer-mindset`) — don't blindly implement players' proposed fixes.
6. **Triage:** Blocker / Important / Nice-to-have.

## Report format

```
Tested: <commands / tests / PIE scenarios>
Result: pass / fail (actual output/metrics)
Unverified: <anything not executed in this session>
Next: <recommended step>
```

## Red flags

"Should compile" · "It compiled, so it plays fine" · "I traced the logic in my head" · ignoring new compiler/cook warnings · claiming multiplayer works after testing single-player PIE · reporting success before checking the Output Log.
