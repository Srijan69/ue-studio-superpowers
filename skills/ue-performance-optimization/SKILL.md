---
name: ue-performance-optimization
description: Use for FPS drops, hitching, memory and measured UE profiling. Skip unmeasured rewrites.
---

# UE5 Performance Optimization

Measure first, change **one** thing, measure again.

## Iron law

**No optimization without a baseline measurement from a representative build.** Optimizing in an empty editor viewport lies.

## Profiling workflow

1. **Set target budget:** platform, resolution, target FPS (`60 FPS = 16.6 ms`, `30 FPS = 33.3 ms`, `120 FPS = 8.3 ms`), memory cap.
2. **Baseline** the same worst-case scene in Standalone or packaged Development. For a closer approximation to Shipping, repeat in packaged **Test** when the engine and platform support it. Confirm required stats and tracing are available. Keep build configuration, hardware, resolution and input sequence fixed for before/after comparisons. Confirm final performance in Shipping.
3. **Identify the bound:** `stat unit` → compare **Frame**, **Game**, **Draw**, **GPU**. Attack the *largest* bound first.
4. **Drill down:**
   - **CPU / Game Thread:** Unreal Insights (CPU Timing, Script/Blueprint trace events, Counters, Bookmarks), `stat game`, `stat tick`, `stat anim` (`-trace=cpu,frame,counters`).
   - **Render / Draw Thread:** `stat scenerendering`, `stat initviews`, draw call counts.
   - **GPU:** `stat gpu`, `ProfileGPU`, Shader Complexity / Quad Overdraw view modes.
   - **Memory / GC / Loads:** `memreport -full`, Unreal Insights Memory/LLM, Size Map, Reference Viewer, `stat gc`.
5. **Fix the single biggest cost** (promote a proven hot BP loop to C++ *only* if CPU/BP VM is the measured bottleneck!).
6. **Re-measure** under the same scenario and log before/after numbers.

## Fixes by bottleneck

- **Game thread (BP & C++):** kill unnecessary `Tick` (events/timers instead); eliminate `Get All Actors Of Class` in hot paths; cache refs; batch/throttle traces; optimize BP VM hot loops or migrate *that function* to C++; pool high-churn projectiles/VFX actors; use Anim Update Rate Optimization & Fast Path; audit AI perception frequency & actor count.
- **Draw / Render thread:** reduce unique material slots & draw calls; instance repeated meshes (`ISM`/`HISM`); audit Nanite vs LODs carefully; check distance culling & HLOD.
- **GPU:** simplify expensive materials (instruction count, texture samples); tame overdraw (foliage, Niagara particles, stacked translucency); budget dynamic shadow-casting lights; tune Lumen/Nanite/VSM scalability settings; verify upscaling (`TSR`/DLSS/FSR) and texture streaming pool.
- **Memory & load times:** break hard-reference chains (Size Map + Reference Viewer!); convert to soft references + async load; resize/compress oversized textures; stream worlds via World Partition / Data Layers.
- **Hitches:** PSO caching (shader compile stutter), pre-warming object pools, moving synchronous loads off gameplay frames, reducing transient `UObject` allocation churn that triggers GC spikes.

## Report format

```markdown
Target: 60 FPS (16.6 ms) on <hardware>
Scenario: <map / combat moment / build config>
Before: Frame __ ms (Game __, Draw __, GPU __)
Bottleneck: Game / Draw / GPU / Memory / Hitch
Change: <one targeted change>
After: Frame __ ms (Game __, Draw __, GPU __)
```

## Red flags

"This BP loop is probably slow, let's rewrite everything in C++" · profiling only in PIE viewport with DebugEditor build · changing five settings at once · degrading visual quality silently without flagging the trade-off.
