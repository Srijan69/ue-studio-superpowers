---
name: ue-packaging-and-release
description: Use for cooking, packaged builds and store release checks. Use build guidance for editor builds.
---

# UE5 Packaging and Release

A build that only runs in PIE is **not** a game. Package early (Vertical Slice!) and keep packaging green.

## Early packaging checklist (Prototype / Vertical Slice)

1. **Project Settings → Maps & Modes:** verify default Game/Editor maps, `GameInstance`, and `GameMode`.
2. **Packaging settings:** confirm target configuration (`Development` / `Test` for QA, `Shipping` for release), *List of maps to include in a packaged build*, compression, and cook settings.
3. **Cook coverage:** verify soft-referenced assets, Data Asset folders, and Asset Manager Primary Asset rules are included in the cook (*Additional Asset Directories to Cook* if needed).
4. **C++ Shipping hygiene:** confirm zero unconditional editor-only modules (`UnrealEd`, `ToolMenus`, etc.) in Runtime `.Build.cs`, and no `WITH_EDITOR`-only APIs leaking outside `#if WITH_EDITOR` guards.
5. **Plugin audit:** confirm every enabled plugin supports the target platform.
6. **Build & smoke-test** (via Editor Package or `RunUAT BuildCookRun` — see `ue-build-and-toolchain`) on a **clean machine or non-dev account**.

## Packaged-build smoke test

Main menu → settings (audio/graphics/controls/accessibility) → start new game → input (keyboard/mouse + controller) → core loop → level transitions → save/quit/relaunch/load → UI scaling (multiple aspect ratios) → alt-tab/fullscreen → performance vs target → clean quit → inspect packaged log for errors/warnings.

## Common packaged-only failures

- **Missing asset at runtime:** soft-ref or map omitted from cook list / Primary Asset rules.
- **C++ Shipping compile failure:** editor-only include/module unguarded (`UnrealEd`, `WITH_EDITOR`), or missing `#include` exposed when Unity builds are disabled.
- **Shipping runtime silent failure:** required side-effect code trapped inside `check(...)` (compiled out completely in Shipping!).
- **Wrong Default Map / GameMode** or missing plugin on target OS.
- **Input broken:** mapping context added only via an editor-only shortcut or wrong startup sequence.
- **First-time shader hitch:** missing PSO caching / precaching strategy.
- **Broken relative file paths** assuming source checkout directories exist at runtime.
- **Debug cheats/logs left active** in Shipping builds.
- **Multiplayer mismatch:** hardcoded `localhost`, missing Online Subsystem config, mismatched server/client build versions.

## Release readiness checklist

Before submission, check the target platform's current official documentation and partner dashboard for SDK requirements, signing, package format, metadata, certification and review deadlines. Record the source, platform and check date. Flag account-only requirements you could not verify.

- **Shipping build** soaked and tested end-to-end (plus Dedicated/Listen server build if MP).
- Version number, build ID, git tag, debug symbols (`.pdb`/symbols) archived for crash symbolication!
- Crash reporting / log retrieval instructions documented.
- Settings menu complete (video, audio, controls/remapping, subtitles/accessibility, language).
- Store/Steam setup: App ID, Online Subsystem/SDK config, depots, cloud saves/achievements (verify current store docs), demo/playtest branch.
- Store page assets: clear hook, capsule art, real-gameplay screenshots, trailer, concise descriptions, tags.
- Legal/compliance: asset/font/audio/plugin licenses verified, credits, privacy policy, age ratings.

## Report format

```markdown
Build: <config> <version/tag> <platform>
Cook/Package OK: yes / no (error/warning summary)
Smoke tested: <checklist items>
Symbols archived: yes / no
Known issues: ...
Release blockers: ...
```
