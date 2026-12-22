# Point 9 — Finishable: AI can safely finish it

This is the point that defines *parbaked* software: the product is designed to be completed
by its buyer, usually with an AI coding agent.

**Minimum evidence (spec):**
- Agent instructions (`AGENTS.md`, `CLAUDE.md`, `.cursor/rules`, `copilot-instructions.md` or
  equivalent) covering build, test, conventions and what not to touch.
- Declared extension points, at minimum branding/theme and configuration.
- A customisation guide and a list of deliberate omissions ("unbaked").
- A **finish trial**: a recorded run in which an AI agent completed a reference customisation
  (rebrand plus one small journey change) with all tests still passing.

## With repository access
- Look for the agent instruction files listed above, and judge whether they're specific to
  this codebase or boilerplate.
- Extension points: a theme or branding layer, a configuration system, a plugin/module
  architecture, an integration adapter interface. Cross-check against `parbake.yaml`
  `extension_points`.
- Customisation guide and `unbaked` list.
- Finish-trial evidence. With permission to execute **and** an isolated copy (a fork or a
  throwaway branch), you may run a mini finish trial yourself: rebrand the app following only
  the repo's guidance, run the tests, and record the result. That counts as `verified`.

## With public information only
- **Closed source → `not_met`.** The buyer's AI can't change code it can't see. Note any
  plugin API or theming, because they still help fit.
- Public source: inspect as above (read-only).

## Judging
- Source available but no agent guidance and no declared extension points → `not_met`. Say
  what would fix it; it is usually cheap.
