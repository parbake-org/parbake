---
name: parbake-manifest
description: Make your own business or web application parbaked, by writing its Parbake manifest (parbake.yaml). Inspects the repository, drafts the user journeys, extension points and "unbaked" list, makes honest Declared-tier claims for each of the ten Parbake points with linked evidence, adds the Parbake badge to the README, and writes a prioritised to-do list for raising the Parbake Level. Use when a developer or software publisher wants to publish their app as parbaked, add parbake.yaml, get a Parbake badge, find out their own Parbake Level, or improve it.
---

# Parbake manifest (for publishers)

Parbake (parbake.org, an open standard created and maintained by ToolTwist) lets publishers
declare that their business application is **parbaked**. That means it is built on purpose to
around 85%, to production quality, so each customer can finish it, usually with AI. The manifest
`parbake.yaml` at the repository root is what makes a package parbaked. Buyers' tools
(`parbake-assess`, `parbake-fit`) read it.

## 1. Inspect the repository
Read the README, docs, routes and navigation, roles and permissions, tests and CI,
deployment files, security tooling, and any agent instruction files. Don't execute anything
unless the user allows it.

## 2. Draft the manifest
Follow the schema in [references/parbake.schema.json](references/parbake.schema.json). The
example [references/example.parbake.yaml](references/example.parbake.yaml) shows the format.
- **package:** name, version, summary, business domain, roles, SPDX licence, repository,
  stack, and size in thousands of lines of code (kloc).
- **journeys:** one per real user task, per role. Use ids like `J-REQUEST-LEAVE`. Mark the
  product's main purpose `core`. Give steps and acceptance criteria. Link the e2e test and the
  user-guide page where they exist.
- **extension_points:** where customisers should make changes: theme, configuration,
  modules, workflows, integrations.
- **unbaked:** capabilities **deliberately** left for the finish, with the reason for each.
  Writing these down is honest and builds buyers' trust.
- **points:** for each of the ten points, `met: true/false`, `tier: declared`, and evidence
  links. Use the minimum evidence listed in
  [references/points-summary.md](references/points-summary.md).

  **Claim a point only if all of its minimum evidence exists.** A false claim will be
  disputed by buyers' assessments. Higher tiers come from the reference scanner (*scanned*)
  or an independent reviewer (*attested*), never from this skill.

Show the user the journeys and claims and get confirmation before writing the file.

## 3. Validate and badge
- If Python with `pyyaml` and `jsonschema` is available, validate the manifest against the
  schema. Quote dates in YAML ("2026-12-22").
- Level = the number of points with `met: true` **and** their minimum evidence linked, each
  entry dated. A point with no evidence linked, or evidence more than 180 days old, does not
  count. Add a badge to the README:

  ```markdown
  [![Parbake 7/10, self-assessed](https://img.shields.io/badge/Parbake_self--assessed-7%2F10-c8873a)](https://parbake.org)
  ```

- The badge must say **self-assessed**: the publisher scored this level, not an independent
  assessor. Never write "accredited", "certified" or "attested" in the badge, README or
  marketing copy. Tell the user that to advertise an **accredited Parbake Level** they need a
  Parbake Accredited Assessor to score the package; the accredited badge then names that
  assessor and is served from the public registry.

## 4. Raise the level
Write `PARBAKE-TODO.md`. For each point not met, list exactly what is missing and the
cheapest way to provide it. Order the list by value to buyers per hour of work.
*Finishable* (agent instructions, declared extension points, customisation guide) is usually
the cheapest gain.
