# Point 10 — Compliant: it is clean to adopt

**Minimum evidence (spec):**
- A clearly stated licence, an SBOM (CycloneDX/SPDX), and dependency licences compatible
  with the product licence.
- A data inventory: personal-data fields, purpose, retention, deletion.
- The core journeys pass automated WCAG 2.2 AA checks with no serious or critical violations.

## With repository access
- `LICENSE`, and licence headers. An SBOM file, or an SBOM generated in CI.
- Dependency licences: copyleft dependencies (GPL/AGPL) inside a permissively licensed or
  proprietary product are a red flag. With permission to execute, run a licence checker.
- Data inventory or privacy documentation; also check the database schema for personal-data
  fields that aren't documented.
- Accessibility: axe or Pa11y in CI, or an accessibility report. With permission to execute
  and a running demo, run an automated axe check on the core journeys.

## With public information only
- Licence or terms of service, privacy policy, DPA, sub-processor list, GDPR/CCPA statements.
- An accessibility conformance report (VPAT/ACR) → `indicated` for accessibility.
- A public demo you may browse: an automated accessibility check of public pages is
  acceptable only if the user has given permission to execute.

## Judging
- All three parts (licence/SBOM, data inventory, accessibility) are needed for `met`. Report
  which part fails.
