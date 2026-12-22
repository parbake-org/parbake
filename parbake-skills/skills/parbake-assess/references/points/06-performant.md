# Point 6 — Performant: performance has been tested

**Minimum evidence (spec):**
- Declared performance targets: concurrent users, p95 response time for core journeys, and
  data volume.
- A load-test script.
- A dated results report showing the targets were met in a stated environment.

## With repository access
- `parbake.yaml` → `performance_targets`.
- Load-test scripts: k6 (`*.js` with `k6` imports), JMeter (`.jmx`), Locust (`locustfile.py`),
  Gatling, Artillery.
- Results: reports in the repository or the docs, or CI artefacts. Record the date and
  environment.

## With public information only
- Published benchmarks or sizing guides with numbers and methods (`indicated`).
- Published case studies with specific scale ("12,000 concurrent users at p95 < 500 ms").
- An SLA describes uptime, not performance. It belongs to *Operable*.

## Judging
- "Fast", "scalable" or "handles millions" without a method → `none`.
- Targets declared but never tested → `not_met`.
