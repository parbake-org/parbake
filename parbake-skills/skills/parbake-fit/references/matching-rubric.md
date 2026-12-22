# Matching rubric and formulas (Parbake Fit v0.1)

## Classes
| Class | Use when | Credit |
|---|---|---|
| **Covered** | The product does this as-is, or with configuration only, including its rules | 1.0 |
| **Adapt** | A similar journey exists; a change is needed that the product's extension points support | 0.75 |
| **Gap** | Nothing equivalent exists; it must be built | 0 |
| **Conflict** | The product's existing behaviour contradicts the need (e.g. it enforces single-currency; the buyer needs multi-currency). Existing behaviour must be changed or removed | 0 |

Edge rules:
- A rule mismatch inside an otherwise matching journey (e.g. two-level vs one-level approval)
  is **Adapt** if an extension point supports it. Otherwise it is **Gap** or **Conflict**.
- An **Adapt** bigger than M is really a **Gap**: classify it as one.
- Unknown product behaviour: classify it pessimistically, and put "verify in demo" in the
  rationale.

## Sizes (person-days with AI assistance)
| | XS | S | M | L | XL |
|---|---|---|---|---|---|
| Adapt | 0.25–0.5 | 0.5–1 | 1–3 | — | — |
| Gap | — | 1–2 | 2–5 | 5–10 | 10–20 |

**Conflict:** size it as a Gap, then go one size up (XL stays XL). It is flagged "rework risk".

## Formulas
```
weight:  must 3 · should 2 · nice 1
Fit %  = round(100 × Σ(weight × credit) / Σ weight)
Must coverage = musts that are Covered or Adapt / total musts
Blocked = any must that is a Conflict

Finish (low–high) =
    Σ Adapt and Gap/Conflict sizes × 1.25        (finish-to-standard uplift: new code carries tests and docs)
  + branding/configuration baseline 0.5–2
  + level debt: Σ over target points the product doesn't meet, per-point range × size factor
```

Level debt per point (days):
- journeys 1–3
- proven 2–8
- tested 3–10
- deployable 1–3
- secured 1–4
- performant 1–3
- operable 1–4
- documented 2–5
- finishable 1–2
- compliant 1–4

Size factor by application size: under 20 kloc ×1.0 · 20–100 kloc ×1.5 · over 100 kloc ×2.5 ·
unknown ×1.5.

Points whose status is unknown (from an estimated range) count as **half** their level-debt
range.

## Confidence
- **High:** the product's journeys came from a scanned or attested `parbake.yaml`, and few
  matches are marked "verify in demo".
- **Medium:** the journeys came from a declared manifest or a repo-access assessment.
- **Low:** you extracted the journeys from public material, or more than 20% of matches say
  "verify in demo".
