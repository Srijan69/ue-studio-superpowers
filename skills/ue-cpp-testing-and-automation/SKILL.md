---
name: ue-cpp-testing-and-automation
description: Use for UE automation tests, regression coverage and headless CI. Use playtesting for subjective feel.
---

# UE5 C++ Testing and Automation

Manual PIE testing alone breaks down fast once you have real C++ systems. Fast automated tests catch logic regressions in seconds and give you confidence to refactor.

## 1. Choose the right test level

| Level | Tool | Speed | Best for |
|---|---|---|---|
| **Pure Unit Test** | `IMPLEMENT_SIMPLE_AUTOMATION_TEST` (no `UWorld` needed) | Milliseconds | Math, damage formulas, inventory stacking, state machines, save migration, sorting, cooldown logic |
| **World / Integration Test** | Automation Test with transient world OR `AFunctionalTest` actor in a test map | Seconds | Component lifecycle, overlaps, spawning, AI perception, replication actors, BP↔C++ contracts |
| **Smoke / Asset Validation** | Data Validation (`IsDataValid`) + headless commandlet | Seconds | Missing icons, negative HP in Data Assets, broken refs, bad naming |
| **Manual / Playtest** | PIE / Net PIE / Packaged build | Minutes | Game feel, camera comfort, readability, pacing, fun |

**Rule of thumb:** push deterministic game rules into pure, world-independent helper structs/functions so 80% of your logic can be unit-tested cleanly without spinning up a full level!

## 2. Test structure & hygiene

- **Naming:** `ProjectName.System.Feature.Behavior` (e.g., `MyGame.Combat.Health.ClampsAtZeroOnOverkill`).
- **Flags:** use `EAutomationTestFlags::EditorContext | EAutomationTestFlags::ProductFilter` (valid across UE 5.3–5.5+). In UE 5.5+, `EAutomationTestFlags` became a scoped `enum class` and combined masks moved to `EAutomationTestFlags_ApplicationContextMask` / `EAutomationTestFlags_FilterMask`; verify exact definitions in your installed `Misc/AutomationTest.h`.
- **AAA pattern:** Arrange → Act → Assert using `TestEqual`, `TestTrue`, `TestFalse`, `TestNotNull`, `TestNearlyEqual`.
- **Test edge cases, not just happy paths:** zero, negative, max clamp, overflow, empty array, duplicate ID, repeated death call (idempotency), null pointer inputs, invalid DataAsset.
- **Deterministic:** never depend on real wall-clock time, random seeds without fixing the seed, or frame rate.
- **One behavior per test:** when it fails, the test name should tell you what broke.
- **Keep tests in a clean folder/module:** e.g., `Source/MyGame/Private/Tests/` (guarded with `#if WITH_DEV_AUTOMATION_TESTS`) or a dedicated `MyGameTests` editor/developer module.

## 3. Running tests headless (CLI / CI)

From the project directory in Windows PowerShell, point `UE_ROOT` at the folder containing `Engine`. Choose a fresh report path for each run.

```powershell
$report = Join-Path $PWD ("Saved/TestReports/" + [guid]::NewGuid())
& "$env:UE_ROOT\Engine\Binaries\Win64\UnrealEditor-Cmd.exe" `
  "$PWD\MyGame.uproject" "-ExecCmds=Automation RunTests MyGame.Combat.; Quit" `
  -unattended -nopause -nosplash -NullRHI -nosound "-ReportExportPath=$report"
if ($LASTEXITCODE -ne 0) { throw "Automation exited with $LASTEXITCODE" }
$result = Get-Content -LiteralPath "$report/index.json" -Raw -ErrorAction Stop | ConvertFrom-Json
if ($result.failed -or $result.succeeded -ne 2) { throw "Expected two passing combat tests" }
```

The [two combat examples](references/test-patterns.md) passed with this command on UE 5.8.4 Win64. A separate deliberate assertion failure returned process exit code 255 on that build. Adjust the filter and expected names/count together. Fail CI on missing reports, unexpected states, skipped cases or zero matches. Check the log and the individual test paths. Use a rendering-enabled run for visual checks. On other hosts, locate the editor executable in that distribution and adapt the shell quoting.

## 4. Regression test workflow for bugs

When fixing any C++ logic bug (`ue-cpp-debugging-and-diagnostics`):
1. Write a failing Automation test reproducing the exact bug condition.
2. Run it and confirm it **fails** for the expected reason.
3. Apply the minimal root-cause fix.
4. Re-run and confirm it **passes** (plus existing suite still green).

## 5. Red flags

- Putting 100% of gameplay rules inside `AActor::Tick` or `UUserWidget` so nothing can be tested without launching a full map.
- Testing mocked internals instead of observable behavior.
- Claiming CI passes when filter typo matched **0 tests**.
- Using `AddExpectedError` broadly to hide real warnings.

## References

- `references/test-patterns.md` contains runnable combat test bodies and a pure damage helper. The health example needs the [component implementation](../ue-cpp-architecture/references/cpp-patterns-and-snippets.md).
