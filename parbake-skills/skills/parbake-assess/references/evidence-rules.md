# Evidence rules (Parbake v0.1, third-party assessment)

## Result

| Result | Use when |
|---|---|
| `met` | The point's **minimum evidence** (see the point file) is present and current. |
| `not_met` | Evidence shows something essential is **absent** or failing: e.g. a public repo with no tests at all, a closed-source product for Finishable, open critical CVEs, a stated lack of backups. |
| `unknown` | You could not find evidence either way. |

**Absence of evidence is `unknown`, not `not_met`**, unless the evidence would certainly be
visible with your access. For example:
- A full repository with no test directory and no test configuration: `not_met` for Tested.
- A closed-source SaaS product with no published testing information: `unknown` for Tested.

## Basis

| Basis | Meaning | Examples |
|---|---|---|
| `verified` | You examined the artefact itself | Read the CI configuration and a recent green run; ran a scanner (with permission); read the e2e tests and matched them to journeys |
| `indicated` | Credible evidence of a kind that is checked or specific, but you didn't examine the artefact | SOC 2 Type II / ISO 27001 certificate; a published penetration-test summary; a status page with 12 months of history; a public VPAT/ACR; detailed admin documentation |
| `none` | Nothing beyond assertions | "Enterprise-grade security", "blazing fast", "fully tested". **Marketing claims never count as evidence.** |

A `met` result needs a basis of `verified` or `indicated`. A basis of `none` can only go with
`unknown` or `not_met`.

## Freshness

Evidence older than **180 days**, or for a different major version, can only support
`indicated`. Note its age.

## Publisher claims (`parbake.yaml`)

For each claimed point, report one of:
- **confirmed:** the evidence supports it;
- **disputed:** the evidence contradicts it; give the reason;
- **unchecked:** you couldn't access the evidence.

Your own result for that point still follows the rules above.

## Partial evidence

If most of a point's minimum evidence is present but one required item is missing, the result
is `not_met`, and the notes say exactly what is missing. Buyers and publishers both need to
know what is missing. Never round up.
