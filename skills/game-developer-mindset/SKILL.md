---
name: game-developer-mindset
description: Use for prototype vs production decisions, technical debt and trade-offs. Use diagnostics for faults.
---

# Game Developer Mindset

## Prototype or production?

- **Prototype mode:** optimizing for *learning speed*. Keep it isolated (`/Sandbox`, feature branch), hard-code throwaway defaults, skip premature extensibility, plan to rewrite or delete it once the question is answered.
- **Production mode:** optimizing for *changeability, stability, and team speed*. Define ownership, invariants, data boundaries, error handling, tests, and clean BP/C++ contracts.
- **The fatal mistake:** letting prototype glue quietly become shipping architecture with zero cleanup, *or* over-engineering a speculative framework before proving the game is fun.

## Engineering decision prompt (ask before big implementations)

1. Is this a **prototype** or **shipping** system?
2. What is the **single source of truth** and ownership lifecycle?
3. What belongs in **C++**, **Blueprint**, and **Data** — and why?
4. What is the **blast radius** if this changes later (save data, BP serialization, replication)?
5. What is the **cheapest reversible way** to test and verify this works?

## References

- `references/engineering-tradeoffs.md`: concrete trade-off scenarios (refactor vs rewrite, abstraction timing, BP-vs-C++ migration triggers, debt ledger format, code review tone examples).

- For diagnosis use [Blueprint debugging](../blueprint-debugging/SKILL.md) or [C++ diagnostics](../ue-cpp-debugging-and-diagnostics/SKILL.md).
- For ownership across languages use [C++ and Blueprint integration](../ue-cpp-bp-integration/SKILL.md). For cross-discipline delivery use [ue-pro-game-dev](../ue-pro-game-dev/SKILL.md).
