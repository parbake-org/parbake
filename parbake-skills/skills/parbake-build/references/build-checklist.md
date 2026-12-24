# Building to a high Parbake Level: the checklist (Parbake v0.1)

The **Parbake Level** is what people often call the "Parbake score". It is the number of the
ten Parbake points a package meets, from 0 to 10, written PB0 to PB10. The points are
independent, so they can be met in any order. A point counts only when **all** of its minimum
evidence exists in the repository. The arrow after each item names the point it serves.

Work in three layers. Set up the cheap foundations once. Then keep the evidence current with
every change, so it never piles up into a project of its own. Then do the heavier checks
before each release.

## A. Once, at the start (or when adopting Parbake part-way through)

- [ ] `parbake.yaml` at the repository root, valid against the schema
  (https://parbake.org/schema/0.1/parbake.schema.json). Fill in the `package` block and the
  roles, and add one journey per real user task per role. Give each journey an id like
  `J-REQUEST-LEAVE`, an actor, a goal, steps and acceptance criteria. Mark the product's main
  purpose `priority: core`. → Journeys
- [ ] An agent instructions file (`AGENTS.md`, `CLAUDE.md` or equivalent). It covers how to
  build and test, the conventions, and what not to touch, and it includes the Parbake snippet.
  → Finishable
- [ ] Extension points declared in `parbake.yaml`, at least **branding/theme** and
  **configuration**. The code must really be organised that way: the theme lives in one place
  and the settings come from the environment. → Finishable
- [ ] An `unbaked` list in `parbake.yaml` of what is deliberately left for each customer to
  finish, with the reason for each. → Finishable
- [ ] One documented command builds the app from a clean checkout. Deployment is code
  (a container image, compose file or IaC). All configuration comes from the environment and
  is documented in `.env.example`. Schema changes are applied by automated migrations, and
  there is demo seed data. → Deployable
- [ ] A CI pipeline runs on every change: unit and integration tests, a coverage report, and
  the end-to-end tests. Scans are added in layer C. → Tested, Proven
- [ ] A `LICENSE` file, with the SPDX id in the manifest. CI generates an SBOM (CycloneDX or
  SPDX), and the dependency licences are checked for compatibility. → Compliant
- [ ] Structured logs, a health/readiness endpoint, and metrics or an error-reporting hook.
  → Operable
- [ ] `performance_targets` declared in the manifest: concurrent users, p95 response time
  for core journeys, and data volume. → Performant

## B. With every feature or change

- [ ] Every new or changed user task has its journey added or updated in `parbake.yaml`, and
  every role still has at least one journey. → Journeys
- [ ] Every core journey has an end-to-end test that drives the real UI in a browser and
  names the journey id. The test is linked from the journey's `test:` field and passes in CI.
  → Proven
- [ ] Unit and integration tests go in with the code, keeping line coverage of the
  application source at 60% or more. → Tested
- [ ] Every core journey has a user-guide page, linked from its `docs:` field. → Documented
- [ ] The end-to-end tests of the core journeys run automated WCAG 2.2 AA checks (for example
  axe), with no serious or critical violations. → Compliant
- [ ] Every new personal-data field goes into the data inventory, with its purpose,
  retention period and how it is deleted. → Compliant
- [ ] Every new setting goes into `.env.example` and the configuration guide. Every schema
  change gets a migration. → Deployable
- [ ] Customisation happens through the declared extension points. Update `AGENTS.md` and
  the customisation guide when a convention changes. → Finishable
- [ ] When authentication or permissions change, update the auth-model document.
  → Secured
- [ ] When the API changes, update the API reference. → Documented

## C. Before each release, and at least every 180 days

- [ ] SAST, dependency (SCA), secrets and container-image scans run against the release
  commit, and a DAST baseline (for example the OWASP ZAP baseline) runs against the running
  app. No critical or high findings are left unresolved, and every accepted exception has a
  written justification. → Secured
- [ ] A load-test script is in the repository. It has been run, and a dated report, which
  states the test environment, shows the targets were met. → Performant
- [ ] A backup procedure exists, a restore has **actually been performed**, and the restore
  is recorded with its date, scope and result. A runbook covers start, stop, upgrade, restore
  and common faults. → Operable
- [ ] There is an admin and configuration guide, and an architecture overview covering the
  components, data model and integrations. → Documented
- [ ] There is a customisation guide. A **finish trial** has been run: a fresh AI agent
  session, given only the repository's guidance, rebrands the app and makes one small
  journey change, with all tests still passing. The transcript or log is kept. → Finishable
- [ ] The `points` block of `parbake.yaml` is up to date. Set `met: true` only where all the
  minimum evidence exists, and use `tier: declared`. Evidence links carry a date and a
  commit. The level is the count of points met. → all points

## Rules

- **Never manufacture evidence.** Don't write tests that assert nothing, exclude code from
  coverage to reach 60%, suppress a scanner finding without a written justification, or
  record a restore or finish trial that did not happen. Assessors re-run the evidence, and a
  false claim gets disputed in public.
- **Ask the developer first** before adding paid services, before running scans or load
  tests against anything other than a local or test environment, and before large
  restructuring.
- **A level you work out from linked, dated evidence is self-assessed.** Write it as
  "PB7 · Self-assessed". A count of points marked met without that evidence is only an
  estimate: "PB8 (est.)". Never
  call it accredited, certified or attested. Only a Parbake Accredited Assessor, independent
  of the publisher, can award an accredited Parbake Level.
- **Evidence lapses** when it is more than 180 days old, or when the package moves to a new
  major version.
- **Scope:** Parbake applies to business and web applications. For anything else, tell the
  developer that the standard does not apply, and offer the general practices above instead.
