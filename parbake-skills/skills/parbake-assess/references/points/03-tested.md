# Point 3 — Tested: the code is tested

**Minimum evidence (spec):**
- Unit and/or integration tests run automatically in CI on every change.
- A coverage report is published, showing at least 60% line coverage of application source
  (provisional v0.1 threshold).

## With repository access
- Test directories and configuration: `jest/vitest.config`, `pytest.ini`, `*_test.go`,
  `src/test/java`, etc. Gauge the scale roughly: number of test files vs source files.
- CI: tests run on push and pull request.
- Coverage: a coverage configuration, a reported figure (Codecov/Coveralls badge, coverage
  artefact, README). Record the figure and where it came from.
- Run the tests or coverage only with permission to execute.

## With public information only
- Public repositories: CI and coverage badges, read-only inspection as above.
- Closed source: `unknown`, unless the vendor publishes specific engineering-quality data.

## Judging
- No coverage figure available → `not_met` (repo access) or `unknown` (public).
- Tests exist but CI doesn't run them → `not_met`.
