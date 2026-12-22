# Point 7 — Operable: it can be run and recovered

**Minimum evidence (spec):**
- Structured logs and a health/readiness endpoint.
- Metrics or error-reporting hooks.
- A backup procedure, **plus a restore that was actually performed and recorded**.
- A runbook covering start, stop, upgrade, restore and common faults.

## With repository access
- Health endpoints (`/health`, `/healthz`, `/ready`); logging libraries configured for
  JSON/structured output; OpenTelemetry, Prometheus, Sentry or similar.
- `docs/ops`, `RUNBOOK.md`, backup scripts, and records of restore tests.

## With public information only
- A status page with history (`indicated` for being operated reliably); an SLA; disaster
  recovery and backup statements with RPO/RTO figures; administrator operations guides for
  self-hosted products.

## Judging
- Backups with no evidence of a tested restore → `not_met`. This is the most commonly
  missing item, so check it specifically.
- For hosted SaaS, judge what the vendor publishes about its own operations, and note that
  the buyer can't operate it themselves.
