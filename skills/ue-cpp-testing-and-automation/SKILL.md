---
name: ue-cpp-testing-and-automation
description: Use when writing, running, or designing automated tests for Unreal Engine 5 C++ or hybrid systems — including UE Automation Tests, Functional Tests, headless CI runs via UnrealEditor-Cmd, testable architecture, and regression tests for fixed bugs.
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

Check your UE install path (`UE_ROOT`) and project path:

```bash
"$UE_ROOT/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" \
  "$(pwd)/MyGame.uproject" \
  -ExecCmds="Automation RunTests MyGame.; Quit" \
  -unattended -nopause -nosplash -NullRHI \
  -ReportExportPath="$(pwd)/Saved/TestReports" \
  -log
```

(On Linux, replace `Win64/UnrealEditor-Cmd.exe` with `Linux/UnrealEditor-Cmd`; on macOS, use `Mac/UnrealEditor-Cmd`.)
Always inspect the exit code **and** the generated test report / log — check that the expected number of tests actually ran (0 matched tests is a silent false pass!).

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

- `references/test-patterns.md`: concrete `IMPLEMENT_SIMPLE_AUTOMATION_TEST` example, testable pure-logic extraction, and regression test template.
