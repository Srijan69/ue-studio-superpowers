---
name: ue-ui-umg-workflow
description: Use for UMG, Common UI, menu focus and HUD input routing. Skip world interaction logic.
---

# UE5 UI / UMG Workflow

UI is the player's window into the game's rules. Keep it **fast to read, responsive to every input device, and strictly decoupled from gameplay logic**.

## Architecture (BP & Hybrid C++)

- **Presentation only:** widgets render state and forward player intents. Health math, purchases, and inventory rules live in Components/Subsystems — never in widget graphs.
- **Event-driven, NEVER per-frame bound:** bind to delegates / Event Dispatchers (`OnHealthChanged`, `OnAmmoChanged`) instead of UMG property-binding functions that poll every frame!
- **One owner:** `PlayerController` (or a `ULocalPlayerSubsystem` / UI Manager) creates and manages widgets cleanly; prefer visibility toggling or a **widget stack** (`Common UI` `UCommonActivatableWidgetStack` if enabled) so Back/Escape behaves predictably.
- **Hybrid C++/UMG sweet spot:** in C++ projects, subclass `UUserWidget` (or `UCommonActivatableWidget`) with `UPROPERTY(meta=(BindWidget))` (or `BindWidgetOptional`) for widget references, clean update methods, and input-routing safety — while designers own layout, animations, fonts, and colors in the UMG Designer!
- **Reusable atomic widgets:** `WBP_Button`, `WBP_StatBar`, `WBP_ItemSlot`, `WBP_ConfirmDialog`.

## Common UI example with a gamepad

With Common UI enabled, check the viewport uses `CommonGameViewportClient` or a compatible subclass. Give each local player a root `UCommonActivatableWidgetStack`.

1. Push a Pause activatable widget. Return the Resume button from `NativeGetDesiredFocusTarget` and request menu input through the screen's desired input config. Use an enabled, visible, focusable button.
2. Open Settings by pushing it above Pause. Focus its first enabled control. Let the top widget handle the configured Back action and deactivate itself. Avoid a second Back binding on the controller that pops both screens.
3. Restore focus to the Settings button on Pause when it reactivates, falling back to Resume. On closing Pause, restore the underlying gameplay input config and cursor state. Keep a gameplay root or restore the default explicitly if the stack empties.

Test using only the gamepad. Navigate, push, go Back twice, and reopen. Each press should close one layer, focus should remain visible, and gameplay should receive no menu clicks.

## Checklist for every screen

1. **Layout & scaling:** proper anchors, DPI scaling rules, safe zones; test 16:9, 16:10, ultrawide, and small window (e.g., 1280×720).
2. **Input & focus:** keyboard/mouse AND controller; set explicit default focus widget; predictable D-pad/stick navigation; handle **Input Mode** (`Game Only`, `UI Only`, `Game & UI`) + mouse cursor visibility and **restore cleanly on close!**
3. **States:** normal, hover, pressed, focused, disabled; empty, loading, error.
4. **Feedback:** audio + subtle motion on focus/click/confirm in < 0.2 s.
5. **Localization:** use **`FText` / Text** (never `FString` / String) for player-facing words; leave ~30% extra horizontal width for translated strings.
6. **Pause safety:** verify game pause state, audio ducking, and input mode restoration on unpause (note: don't assume pause pauses timers inside multiplayer!).
7. **Accessibility:** UI scale slider, color-blind-safe signifiers (icon/shape + color, never color alone), readable font sizes & contrast, subtitle background/size options.

## HUD readability rule

Earn every pixel (respect cognitive load — see `game-designer-mindset`). Show only what the player needs *in motion*: threat/health, objective, active tool/resource, context prompt. Test readability during hectic action, not standing still.

## Common UMG bugs

- Widget invisible (never added to viewport, wrong Z-order, Collapsed/Hidden, offscreen anchor).
- Clicks swallowed by invisible overlay (`Visible` instead of `Self Hit Test Invisible` / `Not Hit-Testable`).
- Gamepad dead (no "Is Focusable" / C++ `SetIsFocusable(true)` in UE 5.2+, or `SetFocus` never called after opening menu).
- Mouse/input locked after closing pause menu (forgot to restore `Game Only` + hide cursor).
- Memory leak / stacked widgets (calling `CreateWidget` repeatedly without removing/reusing).
- Tick hitch from property bindings running every frame across 40 slots.
- C++ `BindWidget` crash on open (exact widget name/type mismatch between `.h` and UMG Designer).
