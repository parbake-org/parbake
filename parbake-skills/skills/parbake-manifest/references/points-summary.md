# The ten Parbake points: minimum evidence (v0.1)

1. **Journeys:** every user journey declared in `parbake.yaml` (id, actor, goal, steps,
   acceptance criteria); every role has at least one; journeys cover the main navigation.
2. **Proven:** every core journey has a browser e2e test referencing its id, passing in CI on
   the claimed commit, with the report kept.
3. **Tested:** unit/integration tests run in CI on every change; a coverage report shows at
   least 60% of application lines.
4. **Deployable:** a one-command build from a clean checkout; deployment as code; env config
   documented (`.env.example`); automated migrations; seed/demo data.
5. **Secured:** SAST, SCA, secrets and container scans; a DAST baseline; no unresolved
   critical/high findings (exceptions justified); the auth model documented.
6. **Performant:** declared targets (users, p95 ms, data volume); a load-test script; a dated
   results report showing the targets were met.
7. **Operable:** structured logs; a health endpoint; metrics or error reporting; a backup
   procedure **with a recorded restore test**; a runbook.
8. **Documented:** a user guide for every core journey; an admin/config guide; an architecture
   overview; an API reference if there's an API.
9. **Finishable:** agent instructions (`AGENTS.md` etc.); declared extension points (at least
   branding and configuration); a customisation guide; an `unbaked` list; a recorded **finish
   trial** (an AI agent rebrands the app and changes one journey using only the repo's
   guidance, with all tests passing).
10. **Compliant:** a licence; an SBOM; licence-compatible dependencies; a personal-data
    inventory (fields, purpose, retention, deletion); core journeys pass WCAG 2.2 AA automated
    checks.

Evidence lapses after 180 days or at a new major version.
