# Point 1 — Journeys: user journeys are specified

**Minimum evidence (spec):**
- Every user journey the package supports is declared in a structured form, with an id,
  actor (role), goal, steps and acceptance criteria.
- Every role has at least one journey.
- The journeys cover the main navigation areas.

## With repository access
- Read `parbake.yaml` → `journeys`. If it is absent, look for user stories, use-case or
  feature specs (`docs/`, `specs/`, `features/*.feature` Gherkin files, issue templates), and
  e2e test names.
- List the roles from the code (role/permission enums, route guards, seed users) and check
  that each one has journeys.
- Compare the journeys with the main navigation (route files, menu components). Large
  navigation areas with no journey are a coverage gap.

## With public information only
- Help-centre articles organised by role and task ("How a manager approves leave"), product
  tours, and feature pages that describe steps.
- This can at most be `indicated`, and only if the documentation reads as a systematic
  per-role task list. Scattered feature blurbs don't count.

## Judging
- `met` needs structured journeys **with acceptance criteria**. Prose help pages without
  acceptance criteria are `not_met` (repo access) or `unknown`/`indicated`-but-not-met
  (public). Say which.

## Always: extract journeys for parbake-fit
Whatever the result, produce the product's journey list from the best available source:
id (`J-...`), title, actor, goal, priority (`core`/`supporting`), source.
