---
name: ue-cpp-debugging-and-diagnostics
description: Use when diagnosing UE5 C++ crashes, access violations, assertions (check/ensure/verify), GC leaks, dangling pointers, Live Coding corruption, UHT/UBT/linker errors, or unexpected native runtime behaviour. Use before proposing any fix.
---

# UE5 C++ Debugging and Diagnostics

Never guess at a C++ crash, GC bug, or linker error. Read the actual callstack, log, and symbol state.

## Iron law

**No C++ fix without a confirmed root cause from evidence (callstack, error code, log, trace, or minimal repro).**

## Diagnostic workflow

1. **Reproduce & classify the failure:**
   - **UHT error** (reflection macro / `.generated.h` / header parsing)
   - **Compiler error** (missing include, type mismatch, constness, API macro)
   - **Linker error** (`LNK2019` / unresolved external symbol → missing module in `.Build.cs`, missing `MYGAME_API`, missing function body, missing `virtual` override/destructor)
   - **Runtime crash / assert** (`check`, `ensure`, `EXCEPTION_ACCESS_VIOLATION`, `Fatal error`)
   - **Silent logic / stale state / GC bug** (Live Coding mismatch, uninitialized member, dangling pointer, wrong authority)
2. **Read the FIRST real error**, not the 40 cascading errors after it.
3. **Gather concrete evidence:**
   - Logs in `Saved/Logs/` and Crash Context in `Saved/Crashes/`
   - Exact callstack with symbols (`.pdb` / `.dSYM` / debug symbols)
   - Debugger (Rider / Visual Studio / LLDB): breakpoint, watch variables, callstack frames, conditional breakpoints
   - `UE_LOG` with a dedicated log category (`DEFINE_LOG_CATEGORY_STATIC` or module `LogMyGame`) — never spam `LogTemp` forever
   - Unreal Insights (CPU, Memory, LLM, Asset Load) for hitches/leaks/race conditions
4. **Form ONE falsifiable hypothesis:** *"X crashes because Y is null/stale/destroyed when Z runs."*
5. **Apply the smallest fix**, verify with a clean rebuild + repro check, and add an Automation regression test when practical.

If three attempts fail, **stop and rethink the ownership/lifecycle model** with the user.

## Assertions: `check` vs `verify` vs `ensure`

| Macro | Behavior in Dev/Debug | Behavior in Shipping | When to use |
|---|---|---|---|
| `check(Expr)` | Halts execution / crashes immediately | Compiled out (expression NOT evaluated!) | Unrecoverable violated invariant ("impossible" state) |
| `verify(Expr)` | Halts if false | **Still evaluates expression**, ignores assert | Expression has required side effects (prefer computing into a `bool` + `check` instead!) |
| `ensure(Expr)` / `ensureMsgf(...)` | Logs callstack once, **keeps running** | Logging/break compiled out by default (`DO_ENSURE=0`); expression IS still evaluated and returns `bool` | Unexpected recoverable bug — great for catching bad data/state in QA |
| `checkf(Expr, ...)` | Crash with contextual message | Compiled out | Invariant violation where context accelerates debugging |

**Critical rule:** NEVER put required side-effect calls inside `check(...)` — they disappear in Shipping builds!

## Common UE5 C++ culprits (check early)

- **Null / dangling `UObject*`:** raw pointer member missing `UPROPERTY()` → garbage collected; or non-owning pointer not wrapped in `TWeakObjectPtr`. Check `IsValid(Ptr)` before use.
- **Accessing `GetWorld()` in constructor:** CDO runs before any world exists! Move runtime lookup to `BeginPlay()` or `Initialize()`.
- **Live Coding ghost crashes:** edited a `.h` (`UPROPERTY`/layout/constructor) and pressed `Ctrl+Alt+F11` instead of closing editor and rebuilding cleanly. Always test a suspected ghost bug after a clean editor restart rebuild!
- **`LNK2019` unresolved external:** forgot module dependency in `*.Build.cs`, forgot `MYGAME_API` on exported class/struct, declared a `UFUNCTION` / `virtual` method without defining it in `.cpp`, or forgot `_Implementation` suffix on a `BlueprintNativeEvent`.
- **`.generated.h` errors:** `#include "MyClass.generated.h"` isn't the **last** include, or missing `GENERATED_BODY()`, or mismatched file name vs class name.
- **Circular header includes:** two `.h` files `#include` each other → forward-declare in `.h`, include in `.cpp`.
- **Delegate dangling `this`:** bound raw `AddRaw(this, ...)` on a `UObject` or failed to unbind in `EndPlay`/`Deinitialize`. Use `AddUObject` / `AddWeakLambda` / `TWeakObjectPtr`.
- **GC / memory leaks:** `obj list class=MyClass`, `obj refs name=MyObj`, `memreport -full` — look for strong `UPROPERTY` references or uncancelled timers/async handles keeping worlds or actors alive after level travel!
- **Uninitialized `UPROPERTY` / plain C++ primitives:** always give inline defaults (`int32 Count = 0; bool bReady = false;`).
- **Iterator invalidation:** mutating `TArray` or `TMap` while iterating forward with range-for.

## Clean temporary diagnostics before finishing

Use a dedicated `LogMyGame` category and sensible verbosity (`Verbose` / `VeryVerbose` for noisy logs, `Warning` / `Error` for actionable issues). Never commit noisy per-frame `UE_LOG(LogTemp, Error, ...)` spam.

## Report format

```markdown
Symptom: ... (exact error code / crash line / repro)
Classification: UHT / Compile / Link / Runtime Crash / GC / Logic / Live Coding
Root cause: ... (evidence: callstack / log / watch value)
Fix: ...
Rebuild type: Live Coding / Full Editor Rebuild
How verified: ...
Regression test: ...
```

## Red flags

"Try clearing `Intermediate/` and `Saved/` first" (sometimes helps corrupted caches, never substitutes for diagnosing an actual bug!) · suppressing warnings with `#pragma` · putting side effects inside `check()` · blindly wrapping every line in `if (!Ptr) return;` to hide broken ownership.
