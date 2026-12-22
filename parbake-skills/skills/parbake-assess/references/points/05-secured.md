# Point 5 — Secured: security has been scanned

**Minimum evidence (spec):**
- SAST, dependency (SCA), secrets and container scans on the assessed version.
- A DAST baseline scan against the running application.
- No unresolved critical/high findings; any exception justified in writing.
- The authentication and authorisation model is documented.

## With repository access
- CI security jobs: CodeQL, Semgrep, Snyk, Dependabot/Renovate, Trivy/Grype, Gitleaks or
  TruffleHog, OWASP ZAP. Check that they run and what they reported recently.
- `SECURITY.md`, open security advisories, the dependency lockfile age.
- With permission to execute, run local read-only scanners if available (e.g. `npm audit` /
  `pip-audit` / `osv-scanner`, `gitleaks detect`, `semgrep --config auto`). **Never run DAST
  or active scans against a system you don't own or haven't been given written permission
  to test.**
- Auth model: documentation of authentication, session handling, roles and permissions.

## With public information only
- Security or trust page; SOC 2 Type II or ISO 27001 certification (`indicated`); a
  published pen-test summary; a bug bounty.
- CVE history: search NVD/GitHub advisories for the product. Note how quickly past issues
  were fixed.

## Judging
- A certification alone doesn't prove the *scans* were done, but it is strong `indicated`
  evidence. Say so.
- Known unpatched critical/high CVEs in the current version → `not_met`.
