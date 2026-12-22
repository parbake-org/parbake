# Point 2 — Proven: journeys are verified by automated tests

**Minimum evidence (spec):**
- Every *core* journey has an end-to-end test that drives the real UI in a browser and
  references the journey.
- Those tests pass in CI on the assessed commit, and a test report is kept.

## With repository access
- Look for e2e suites: `playwright.config.*`, `cypress/`, `e2e/`, `tests/e2e`, Selenium or
  WebdriverIO configuration.
- Map tests to core journeys by journey id, test name or the flow being exercised. Record
  the coverage, e.g. "7 of 9 core journeys have e2e tests".
- Check that CI actually runs them (`.github/workflows/*`, `.gitlab-ci.yml`, etc.), and find
  the latest run status if it's visible (CI badges, the Actions page).
- Run the suite only if the user has given permission to execute.

## With public information only
- Public open-source repositories: as above, read-only.
- Closed source: almost always `unknown`. A vendor's published QA or testing-practice report
  with specifics can be `indicated`, but not if it's generic.

## Judging
- If any core journey has no e2e test, the result is `not_met`. List the missing ones.
- Unit tests that call the API directly don't count as e2e. They belong to *Tested*.
