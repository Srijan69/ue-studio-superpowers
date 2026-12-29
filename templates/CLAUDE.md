# CLAUDE.md — Unreal Engine 5 (Blueprints + C++)

This project uses the **UE Studio Superpowers** skill library.

Use `using-ue-skills` when the choice is unclear. Choose one primary skill for the current task and at most two helpers for concrete gaps. Simple questions and tiny fixes can skip routing and planning.

- Mindset: `game-designer-mindset`, `game-developer-mindset`, `ue-pro-game-dev`
- Process: `game-brainstorming`, `scope-and-vertical-slice`, `game-design-docs`, `ue-writing-plans`, `ue-executing-plans`, `ue-mcp-workflow`, `ue-verification-and-playtesting`
- Blueprints: `blueprint-architecture`, `blueprint-debugging`
- C++ & Hybrid: `ue-cpp-architecture`, `ue-cpp-bp-integration`, `ue-cpp-debugging-and-diagnostics`, `ue-cpp-testing-and-automation`, `ue-build-and-toolchain`, `ue-gas-and-ability-systems`
- Gameplay/Craft: `ue-multiplayer-and-replication`, `level-design-workflow`, `game-feel-and-juice`, `gameplay-ai-design`, `ue-ui-umg-workflow`, `ue-data-and-save-systems`
- Delivery: `ue-performance-optimization`, `ue-project-hygiene`, `game-production-planning`, `ue-review-checklist`, `ue-packaging-and-release`

Key rules:
1. For new mechanics agree on behavior and ownership first. A small feature needs one chat approval. Bug fixes and approved work can proceed directly.
2. Never claim something compiles or works without fresh evidence from this session.
3. Flag full editor rebuilds whenever C++ headers, reflection macros, or `.Build.cs` files change.
4. Keep changes minimal, safe, and reversible; ask before deleting or renaming reflected types (use Core Redirects).
5. Explicit user instructions always override skill defaults.
