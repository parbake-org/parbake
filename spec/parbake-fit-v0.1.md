# Parbake Fit — evaluating fit and estimating the finish

**Version 0.1 (draft)** · companion method to the Parbake standard · CC BY 4.0

Parbake Level says how well a package was built. **Parbake Fit** answers two questions for a
particular buyer:
- How well does this package match what I need?
- How much work is it to finish it for me?

## 1. Inputs

| Side | Input | Source |
|---|---|---|
| Package | Declared journeys, extension points, unbaked list, Level | `parbake.yaml` |
| Package (no manifest) | Journeys inferred by AI from routes, UI, tests and docs | Extraction. Confidence is capped at **Low** |
| Buyer | Required journeys, priorities, constraints, target Level | Fit interview (section 2) → `fit-request.yaml` |

## 2. The fit interview (AI-guided, interactive)

1. **Context:** organisation, industry, size, the problem being solved.
2. **Roles:** who will use the system (e.g. employee, manager, administrator, customer).
3. **Journeys:** for each role, "walk me through what this person needs to do". The AI turns
   each answer into a journey (actor, goal, steps) and plays it back for confirmation.
4. **Priorities:** each journey is marked **Must**, **Should** or **Nice**.
5. **Constraints:** hosting, integrations, compliance, languages, branding, data volumes.
6. **Target quality:** which Parbake points the finished system must meet. The default is all
   points the package already meets, plus Secured and Operable.
7. **Confirm:** the buyer reviews and edits the list before matching starts.

## 3. Matching

The AI maps each required journey to the package's journeys and classifies it:

| Class | Meaning | Credit |
|---|---|---|
| **Covered** | The package does this as-is, or with configuration only | 1.0 |
| **Adapt** | A similar journey exists; a small change is needed | 0.75 |
| **Gap** | Nothing equivalent; it must be built | 0 |
| **Conflict** | The package's behaviour contradicts the need, so existing behaviour must change | 0 |

Every classification records a **rationale** and the **matched journey ids**, so a person can
challenge it.

Edge rules:
- An Adapt larger than M is classified as a Gap.
- Where the product's behaviour is unknown, classify pessimistically and mark the match
  **verify in demo**.

## 4. Fit score

```
weight: Must = 3, Should = 2, Nice = 1
Fit %  = round(100 × Σ(weight × credit) / Σ(weight))
```

The report also states:
- **Must coverage**, e.g. "Must-haves: 9 of 10 covered or adaptable".
- **Blocked**, shown prominently whenever any Must journey is a Conflict, whatever the score.

## 5. Finish estimate

The estimate is in **person-days with AI assistance**. It is always given as a **range**, and
can be converted to cost at the buyer's rate.

| Item | Low–high (days) |
|---|---|
| Adapt: XS / S / M | 0.25–0.5 / 0.5–1 / 1–3 |
| Gap: S / M / L / XL | 1–2 / 2–5 / 5–10 / 10–20 |
| Conflict | the Gap size one class larger, flagged "rework risk" |
| Branding and configuration baseline | 0.5–2 |
| **Finish-to-standard uplift**: new code must carry the same points (tests, docs) | +25% on Adapt and Gap work |
| **Level debt**: each target point the package doesn't meet (see below) | per-point range × size factor |

Level debt per point (days, before the size factor):

| Point | Days | Point | Days |
|---|---|---|---|
| Journeys | 1–3 | Performant | 1–3 |
| Proven | 2–8 | Operable | 1–4 |
| Tested | 3–10 | Documented | 2–5 |
| Deployable | 1–3 | Finishable | 1–2 |
| Secured | 1–4 | Compliant | 1–4 |

The size factor depends on the amount of application source: under 20k lines ×1.0; 20k–100k
lines ×1.5; over 100k lines ×2.5; unknown ×1.5. A target point whose status is *unknown* (in a
third-party assessment) counts at half its range.

The AI assigns each journey's size class (XS–XL) and explains why, based on the amount of
code the change touches and the extension points available.

**Confidence:**
- **High:** the manifest is Scanned or better and most matches are close.
- **Medium:** the manifest is Declared.
- **Low:** the journeys were extracted by AI because there is no manifest, or more than 20%
  of matches are marked "verify in demo".

*All figures are v0.1 heuristics. They will be recalibrated against the actual effort of real
finishes (section 7).*

## 6. Output: the Fit Report

- The headline: **PB8 · Fit 84% · Finish 6–10 days · Confidence: Medium**.
- A journey table: required journey → class → matched package journey → size → rationale.
- Level debt against the buyer's target points.
- Risks: conflicts, constraints the package can't meet, unbaked items the buyer needs.
- **The finish work order**: the Adapt, Gap and Conflict items written as tasks, ready to hand
  to an AI coding agent. The report is designed to be the input to the finishing work.

## 7. Calibration

Every finish carried out through a conforming tool can record **estimated vs actual** effort
per item. The size ranges above are revised from that data in later versions.
