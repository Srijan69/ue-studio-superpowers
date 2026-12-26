# CLAUDE.md — Unreal Engine 5 (Blueprints + C++)

This project uses the **UE Studio Superpowers** skill library.

Before responding or making edits on any game-development task, read `using-ue-skills` and follow the relevant skill(s):
- Mindset: `game-designer-mindset`, `game-developer-mindset`, `ue-pro-game-dev`
- Process: `game-brainstorming`, `scope-and-vertical-slice`, `game-design-docs`, `ue-writing-plans`, `ue-executing-plans`, `ue-mcp-workflow`, `ue-verification-and-playtesting`
- Blueprints: `blueprint-architecture`, `blueprint-debugging`
- C++ & Hybrid: `ue-cpp-architecture`, `ue-cpp-bp-integration`, `ue-cpp-debugging-and-diagnostics`, `ue-cpp-testing-and-automation`, `ue-build-and-toolchain`, `ue-gas-and-ability-systems`
- Gameplay/Craft: `ue-multiplayer-and-replication`, `level-design-workflow`, `game-feel-and-juice`, `gameplay-ai-design`, `ue-ui-umg-workflow`, `ue-data-and-save-systems`
- Delivery: `ue-performance-optimization`, `ue-project-hygiene`, `game-production-planning`, `ue-review-checklist`, `ue-packaging-and-release`

Key rules:
1. Design and agree on the BP / C++ / Data split before creating code or assets.
2. Never claim something compiles or works without fresh evidence from this session.
3. Flag full editor rebuilds whenever C++ headers, reflection macros, or `.Build.cs` files change.
4. Keep changes minimal, safe, and reversible; ask before deleting or renaming reflected types (use Core Redirects).
5. Explicit user instructions always override skill defaults.
