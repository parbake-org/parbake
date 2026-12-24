---
name: parbake-build
description: Keep a business or web application at a high Parbake Level (the "Parbake score", parbake.org) while you develop it. Applies the Parbake build checklist as you code. Keeps parbake.yaml journeys current; adds an end-to-end test, a user-guide page and an accessibility check for each core journey; keeps test coverage, deployability, extension points and the personal-data inventory up to date; and lists what must be done before each release. Use when a developer asks to build to Parbake, to keep a high Parbake score or level, or to make development "parbake-ready", or mentions parbake.org while asking for code changes. Also use at the end of each feature in a project whose agent instructions mention Parbake.
---

# Parbake build (while developing)

Parbake (parbake.org, an open standard created and maintained by ToolTwist) grades business
and web applications on ten production-quality points. The **Parbake Level**, which people
often call the "Parbake score", is the number of points met (PB0 to PB10). A point counts only
when all of its minimum evidence exists. This skill keeps that evidence growing alongside
the code, rather than leaving it to a scramble before release.

The checklist is in [references/build-checklist.md](references/build-checklist.md). Read it
before starting. Its three layers are: A, once at the start; B, with every change; C, before
each release.

## 1. Once per project
1. **Check the scope.** Parbake covers business and web applications. If the project is
   something else, say so and stop.
2. **Make the goal persistent.** Offer to add
   [references/agents-snippet.md](references/agents-snippet.md) to the project's agent
   instructions file (`AGENTS.md`, `CLAUDE.md` or equivalent; create `AGENTS.md` if there is
   none). This keeps the goal in front of every future session. Ask before editing.
3. **Get a manifest.** If `parbake.yaml` is missing, draft one. Use the `parbake-manifest`
   skill if it is installed. Otherwise follow
   [references/parbake.schema.json](references/parbake.schema.json) and
   [references/example.parbake.yaml](references/example.parbake.yaml). Confirm the roles and
   journeys with the developer before writing the file.
4. **Find where the project stands.** For each of the ten points, check which minimum
   evidence already exists. Show a short table (point, met or not, what is missing) and the
   current self-assessed level. Agree which points to target now. Performant, Operable and
   Compliant often wait until closer to the first release. Journeys, Proven, Tested,
   Deployable and Finishable are cheapest when started early.
5. Work through layer A of the checklist for the agreed points.

## 2. With every change
Apply layer B of the checklist as part of the change itself, not as a later chore. A feature
is not done until its journey, its end-to-end test, its user-guide page and its accessibility
check are done. When you finish a change, add one line per affected point to your summary,
for example:

> Proven: added `e2e/approve-leave.spec.ts` for `J-APPROVE-LEAVE`.

## 3. Before a release
Work through layer C. Several items need something run: scans, the load test, the restore.
Get the developer's agreement before running anything against an environment other than a
local or test one, and before adding any paid service. Items that a person must do, such as
a real restore or the finish trial in a fresh session, go on a list for the developer. Never
record them as done yourself.

## 4. Update the manifest and the level
- In the `points` block, set `met: true` only where all of the point's minimum evidence
  exists. Use `tier: declared`, and give evidence links with a date (quoted in YAML, e.g.
  "2026-12-22") and a commit.
- Level = the number of points with `met: true`. Report it as **"PB7 · Self-assessed"**.
- Keep `PARBAKE-TODO.md` listing what each unmet point still needs, cheapest first.

## Rules
- **Never manufacture evidence.** This means no empty tests, no coverage exclusions made to
  reach 60%, no unexplained scanner suppressions, and no records of restores or finish trials
  that did not happen. Assessors re-run the evidence. A real PB6 is worth more than a disputed
  PB9.
- **A level you work out from linked, dated evidence is self-assessed.** Without that
  evidence it is only an estimate, "PB8 (est.)". Never write "accredited", "certified" or
  "attested". An accredited Parbake Level comes only from an independent Parbake Accredited
  Assessor and appears in the public registry.
- **Don't sacrifice the developer's priorities.** If a Parbake item conflicts with what the
  developer asked for, say so and let them choose.
