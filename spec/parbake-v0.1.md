# Parbake — the finish standard for AI-completable software

**Version 0.1 (draft)** · created and maintained by ToolTwist · licence CC BY 4.0

> **Parbaked, not half-baked.** Software built on purpose to be finished by its buyer, and
> graded on how well it was built.

---

## 1. Why "Parbake"? (for people who don't bake)

**Par-baking** (short for *partial baking*) is how bakeries supply "freshly baked" bread at scale.

1. A central bakery bakes each loaf **about 80% of the way**. The structure is set, the crumb is
   cooked, and the loaf is safe and stable, but it hasn't been browned.
2. The loaf is shipped to a supermarket, café or restaurant.
3. There it is **finished in a local oven** for a few minutes, so each customer gets bread that
   is hot, fresh and finished exactly how and when they want it.

Par-baked bread is not *half-baked* bread. Half-baked means badly made. Par-baked means
**deliberately and expertly made to be finished somewhere else.**

**Parbaked software works the same way.** A developer builds a business application to roughly
80–90% of what any one customer needs, at full production quality, with clear places to
customise it. Each customer then **finishes** it, usually with AI, adding their branding,
their own rules and any missing user journeys. The result fits them exactly.

Why do it this way? An application built to 100% for one customer fits that customer and
nobody else. An application built to 85% and finished with AI can fit thousands.

## 2. Scope

Parbake v0.x covers **business and web applications sold or distributed as a solution to a
business problem**: things an organisation adopts to run a process (HR, CRM, bookings,
inventory and so on). Libraries, APIs, SDKs and command-line tools are out of scope.

## 3. Vocabulary

| Term | Meaning |
|---|---|
| **Parbake** | This standard. |
| **parbaked** (adj.) | A package published with a valid Parbake manifest (`parbake.yaml`). |
| **Parbake Level** | 0–10: how many of the ten Parbake points the package has met. Written **"Parbake 8"** or **"PB8"**. |
| **Point** | One of the ten production-quality criteria in section 5. Each is met or not met. |
| **Tier** | How a point's evidence was obtained: **Declared**, **Scanned** or **Attested** (section 6). |
| **Accredited level** | A Parbake Level scored by an independent Parbake Accredited Assessor and recorded as a current credential in the public registry (section 6). |
| **Self-assessed** | Any Parbake Level the publisher scored itself, by hand, with the Parbake Skills or with a scanner (section 6). |
| **Finish** | The work one customer needs to make a parbaked package fit them. |
| **Fit** | How closely a package's user journeys match one customer's required journeys (0–100%). See the companion method, *Parbake Fit*. |
| **Unbaked** | A capability the package deliberately leaves for the finish, declared in the manifest. |

**The Level measures how well the package was baked, not how much of it was baked.**
A PB10 package can still be deliberately 80% complete. Feature coverage for a particular
customer is measured by *Fit*.

The headline summary of a package for a specific buyer is:

> **PB8 · Fit 84% · Finish 6–10 days**

## 4. Level calculation

- **Level = the number of points met** (0–10). The points are independent and not sequential:
  a package can meet point 9 without point 6.
- The badge shows **all ten segments**, lit or unlit, so two PB7 packages can be told apart
  at a glance.
- A package with a valid manifest and no points met is **PB0**. It is still parbaked: it has
  declared what it is and what it is not.

## 5. The ten points

Each point lists its **minimum evidence**. Items marked *(auto)* can be checked by the
reference scanner. Items marked *(review)* need a person, or an AI review recorded as evidence.

### 1. Journeys: user journeys are specified
- Every user journey the package supports is declared in `parbake.yaml`, with an id, actor
  (role), goal, steps and acceptance criteria. *(auto: schema-valid)*
- Every role named in the package has at least one journey. *(auto)*
- The journeys cover the package's main navigation areas. *(review)*

### 2. Proven: journeys are verified by automated tests
- Every journey with `priority: core` has an end-to-end test that drives the real UI in a
  browser and references the journey id. *(auto)*
- Those tests pass in CI on the commit being claimed, and the test report is stored as an
  artefact. *(auto)*

### 3. Tested: the code is tested
- Unit and/or integration tests run automatically in CI on every change. *(auto)*
- A coverage report is published. Line coverage of application source is at least 60%.
  *(auto; the threshold is provisional for v0.1)*

### 4. Deployable: build and deploy are reproducible
- One documented command builds the application from a clean checkout. *(auto)*
- Deployment is defined as code (container image, compose file, IaC). *(auto)*
- All configuration comes from the environment and is documented (e.g. `.env.example`).
  *(auto)*
- Database schema changes are applied by automated migrations, and demo seed data is
  provided. *(auto/review)*

### 5. Secured: security has been scanned
- SAST, dependency (SCA), secrets and container-image scans run against the claimed commit.
  *(auto)*
- A DAST baseline scan (e.g. OWASP ZAP baseline) runs against the running application.
  *(auto)*
- There are no unresolved critical or high findings. Each accepted exception carries a
  written justification. *(auto/review)*
- The authentication and authorisation model is documented. *(review)*

### 6. Performant: performance has been tested
- Performance targets are declared in the manifest: concurrent users, p95 response time for
  core journeys, and data volume. *(auto)*
- A load-test script is in the repository. *(auto)*
- A dated results report shows the targets were met, and states the test environment.
  *(auto/review)*

### 7. Operable: it can be run and recovered
- Logs are structured, and there is a health/readiness endpoint. *(auto)*
- Metrics or error-reporting hooks exist. *(review)*
- A backup procedure exists **and a restore has been performed and recorded**. *(review)*
- A runbook covers start, stop, upgrade, restore and common faults. *(review)*

### 8. Documented: people can use and administer it
- A user guide covers every core journey. *(auto: links per journey id; review: quality)*
- There is an administration and configuration guide. *(review)*
- There is an architecture overview: components, data model and integrations. *(review)*
- There is an API reference, if the package exposes an API. *(auto/review)*

### 9. Finishable: AI can safely finish it
This point is what makes Parbake specific to the AI era.
- Agent instructions (`AGENTS.md` or equivalent) cover build, test, conventions, and what
  not to touch. *(auto: exists; review: quality)*
- Extension points are declared in the manifest, at minimum **branding/theme** and
  **configuration**. *(auto)*
- A customisation guide exists, and the deliberate omissions are listed as `unbaked`.
  *(auto/review)*
- **Finish trial:** an AI agent following only the repo's guidance completed a reference
  customisation (rebrand, plus one small journey change) with all tests still passing. The
  transcript or log is kept as evidence. *(review)*

### 10. Compliant: it is clean to adopt
- The licence is stated clearly. There is an SBOM (CycloneDX or SPDX), and the dependency
  licences are compatible with the package licence. *(auto)*
- There is a data inventory: the personal-data fields, their purpose, retention, and how
  they are deleted. *(review)*
- The core journeys pass automated WCAG 2.2 AA checks with no serious or critical
  violations. *(auto)*

## 6. Evidence tiers

Every point a package claims carries one of three tiers:

| Tier | Meaning |
|---|---|
| **Declared** | The publisher asserts it and links evidence. |
| **Scanned** | The reference scanner (or a conforming one) produced or verified the evidence. |
| **Attested** | A **Parbake Accredited Assessor** independent of the publisher verified it, and issued a time-limited credential recorded in the public registry (see the accreditation scheme). |

Each segment's own tier can be inspected in the manifest.

### Showing a level in public: who scored it

Any public display of a Parbake Level (badge, website, listing, advert or tender response) must
say who scored it, next to the number:

- **Accredited:** the level awarded on a current credential in the public registry, issued
  by a Parbake Accredited Assessor independent of the publisher. The display names the
  assessor and links to the registry record, e.g.
  **"PB8 · Accredited · Example Assurance Ltd"**. Only the level on the credential may be shown
  this way, and only for the package version it covers.
- **Self-assessed:** every other level, including one built from Declared or Scanned evidence,
  or produced by the publisher running the Parbake Skills on its own package, e.g.
  **"PB7 · Self-assessed"**.

A self-assessed level must never be described as accredited, certified or attested.

## 7. Freshness

A claim applies to a specific commit or version. It **lapses** when either:
- its evidence is more than 180 days old, or
- the package moves to a new major version without the claim being re-checked.

Lapsed points are unlit on the badge.

## 8. Conformance

A package may describe itself as "parbaked" or "Parbake N" only if all three hold:
1. a `parbake.yaml` valid against the published schema is at the repository root;
2. every point counted in N has its minimum evidence linked;
3. the stated tier is accurate. **Attested** may be claimed only while a matching, unrevoked
   credential is in the registry;
4. every public display of the level says who scored it, as section 6 requires.

## 9. Third-party assessments

Anyone may **assess** a product against Parbake, including products whose publishers have
made no claim. An assessment is not a claim. It is reported differently:

- Each point gets a result (**met**, **not met** or **unknown**) and an evidence basis:
  - **Verified:** the assessor examined the artefacts directly (code, CI results, scans they ran).
  - **Indicated:** credible public evidence (documentation, certifications, published reports).
    Marketing statements alone never count.
  - **None:** no evidence found. The result must then be *unknown* or *not met*.
- The level is reported as an **estimated range**:
  - low = points met;
  - high = low + points unknown;
  - also stated: how many of the met points are Verified.

  For example: **"PB 5–8 (est.) · 2 verified"**. If nothing is unknown, it is written
  **"PB 6 (est.)"**.
- An assessment always states the assessor, the date, the access it had (repository or
  public information) and the spec version.
- If the product publishes a `parbake.yaml`, the assessment reports each claim as
  **confirmed**, **disputed** or **unchecked**.

---

### Change log
- 0.1 (2026-12): first draft for internal pilot on WBSP variants.
- 0.1 (2026-12-22 revision): added the rule that every public level says who scored it
  (accredited or self-assessed), replacing the "lowest tier" badge headline.
