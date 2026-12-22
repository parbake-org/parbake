#!/usr/bin/env python3
"""Score a Parbake Fit matrix (Parbake Fit v0.1).

Usage: python3 fit_score.py fit-matrix.json [--json]
Standard library only. Prints a headline per product, ranked by fit, then by finish effort.
"""
import json
import math
import sys

WEIGHT = {"must": 3, "should": 2, "nice": 1}
CREDIT = {"covered": 1.0, "adapt": 0.75, "gap": 0.0, "conflict": 0.0}
ADAPT = {"XS": (0.25, 0.5), "S": (0.5, 1), "M": (1, 3)}
GAP = {"S": (1, 2), "M": (2, 5), "L": (5, 10), "XL": (10, 20)}
ORDER = ["XS", "S", "M", "L", "XL"]
UPLIFT = 1.25
BASELINE = (0.5, 2)
LEVEL_DEBT = {"journeys": (1, 3), "proven": (2, 8), "tested": (3, 10), "deployable": (1, 3),
              "secured": (1, 4), "performant": (1, 3), "operable": (1, 4),
              "documented": (2, 5), "finishable": (1, 2), "compliant": (1, 4)}


def size_factor(kloc):
    if kloc is None:
        return 1.5
    return 1.0 if kloc < 20 else 1.5 if kloc <= 100 else 2.5


def half_round(x):
    return math.floor(x * 2 + 0.5) / 2


def fmt(x):
    return f"{x:g}"


def score_product(product, requirements, target_points):
    problems, flags = [], []
    reqs = {r["id"]: r for r in requirements}
    matches = {m["req"]: m for m in product.get("matches", [])}
    for rid in reqs:
        if rid not in matches:
            problems.append(f"no match recorded for requirement {rid}")
    for rid in matches:
        if rid not in reqs:
            problems.append(f"match for unknown requirement {rid}")

    num = den = 0.0
    musts = musts_ok = 0
    blocked, verify = [], 0
    work_lo = work_hi = 0.0
    for rid, req in reqs.items():
        w = WEIGHT[req["priority"]]
        den += w
        m = matches.get(rid)
        if not m:
            continue
        cls, size = m["class"], m.get("size")
        num += w * CREDIT[cls]
        verify += bool(m.get("verify_in_demo"))
        if req["priority"] == "must":
            musts += 1
            musts_ok += cls in ("covered", "adapt")
            if cls == "conflict":
                blocked.append(rid)
        if cls == "adapt":
            if size not in ADAPT:
                problems.append(f"{rid}: adapt size must be XS/S/M (larger is a gap)")
                continue
            lo, hi = ADAPT[size]
        elif cls in ("gap", "conflict"):
            if size not in GAP:
                problems.append(f"{rid}: {cls} size must be S/M/L/XL")
                continue
            if cls == "conflict":
                size = ORDER[min(ORDER.index(size) + 1, len(ORDER) - 1)]
                flags.append(f"{rid}: conflict, rework risk")
            lo, hi = GAP[size]
        else:
            continue
        work_lo += lo
        work_hi += hi

    sf = size_factor(product.get("size_kloc"))
    not_met = set(product.get("points_not_met", []))
    unknown = set(product.get("points_unknown", []))
    debt_lo = debt_hi = 0.0
    for p in target_points:
        if p not in LEVEL_DEBT:
            problems.append(f"unknown target point {p}")
            continue
        share = 1.0 if p in not_met else 0.5 if p in unknown else 0.0
        debt_lo += LEVEL_DEBT[p][0] * sf * share
        debt_hi += LEVEL_DEBT[p][1] * sf * share

    finish_lo = half_round(work_lo * UPLIFT + BASELINE[0] + debt_lo)
    finish_hi = half_round(work_hi * UPLIFT + BASELINE[1] + debt_hi)
    fit = round(100 * num / den) if den else 0
    confidence = product.get("confidence", "low")
    if reqs and verify / len(reqs) > 0.2:
        confidence = "low"
    parts = [p for p in [product.get("level"), f"Fit {fit}%",
                         f"Finish {fmt(finish_lo)}–{fmt(finish_hi)} days",
                         f"Confidence: {confidence.capitalize()}"] if p]
    headline = " · ".join(parts) + (" · BLOCKED" if blocked else "")
    return {
        "name": product["name"], "fit": fit, "must_coverage": f"{musts_ok}/{musts}",
        "blocked": blocked, "finish": [finish_lo, finish_hi],
        "breakdown": {"journey_work": [half_round(work_lo * UPLIFT), half_round(work_hi * UPLIFT)],
                      "baseline": list(BASELINE),
                      "level_debt": [half_round(debt_lo), half_round(debt_hi)],
                      "size_factor": sf},
        "confidence": confidence, "flags": flags, "headline": headline, "problems": problems,
    }


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        matrix = json.load(f)
    reqs = matrix["requirements"]
    target = matrix.get("target_points", [])
    results = [score_product(p, reqs, target) for p in matrix["products"]]
    results.sort(key=lambda r: (bool(r["blocked"]), -r["fit"], r["finish"][0]))
    if "--json" in sys.argv:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for i, r in enumerate(results, 1):
            print(f"{i}. {r['name']}: {r['headline']}")
            b = r["breakdown"]
            print(f"   must-haves {r['must_coverage']} · journey work {fmt(b['journey_work'][0])}–"
                  f"{fmt(b['journey_work'][1])} · baseline {fmt(b['baseline'][0])}–{fmt(b['baseline'][1])}"
                  f" · level debt {fmt(b['level_debt'][0])}–{fmt(b['level_debt'][1])} (×{b['size_factor']})")
            for fl in r["flags"]:
                print("   !", fl)
            for p in r["problems"]:
                print("   WARNING:", p)
    sys.exit(1 if any(r["problems"] for r in results) else 0)


if __name__ == "__main__":
    main()
