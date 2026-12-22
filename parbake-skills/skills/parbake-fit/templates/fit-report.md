# Parbake Fit report: {{organisation}}

{{date}} · requirements confirmed by {{who}} · {{n}} journeys ({{m}} must-haves)

## Result
| Rank | Product | Level | Fit | Must-haves | Finish (days) | Confidence | Blocked |
|---|---|---|---|---|---|---|---|
| 1 | {{name}} | {{PB…}} | {{fit}}% | {{x/y}} | {{lo–hi}} | {{…}} | {{—/journey ids}} |

{{Two or three sentences: the recommendation, the deciding differences, what to verify in a demo.}}

## Journey by journey
| Requirement | Priority | {{Product A}} | {{Product B}} |
|---|---|---|---|
| J-R01 Request leave | must | Covered | Covered |
| J-R02 … | must | Adapt (S): {{rationale}} | **Conflict**: {{rationale}} |

## Effort breakdown — {{product}}
| Item | Days |
|---|---|
| Journey work (incl. 25% finish-to-standard uplift) | {{…}} |
| Branding and configuration | 0.5–2 |
| Level debt ({{target points not met}}) | {{…}} |
| **Total** | **{{lo–hi}}** |

## Risks and things to verify
- {{conflicts, unmet constraints, unbaked items you need, "verify in demo" items}}

## Finish work order — {{chosen product}}
Tasks for an AI coding agent, in suggested order. Each task names its extension point and
acceptance criteria.

1. **{{J-R02}} — Two-level approval over 5 days** · extend `approval-workflow`
   (src/modules/approvals/) · Acceptance: {{…}} · Add an e2e test referencing J-R02.
2. …

---
<sub>Produced with Parbake Fit v0.1 (parbake.org, an open standard created and maintained by
ToolTwist). Effort figures are heuristic ranges in person-days with AI assistance, not quotes.</sub>
