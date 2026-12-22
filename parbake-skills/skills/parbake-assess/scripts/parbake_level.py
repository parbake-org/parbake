#!/usr/bin/env python3
"""Compute the Parbake Level (spec v0.1 §9) from a parbake-assessment.json file.

Usage: python3 parbake_level.py parbake-assessment.json [--json]
Standard library only.
"""
import json
import sys

POINTS = ["journeys", "proven", "tested", "deployable", "secured",
          "performant", "operable", "documented", "finishable", "compliant"]
RESULTS = {"met", "not_met", "unknown"}
BASES = {"verified", "indicated", "none"}
SEGMENT = {"met": "■", "not_met": "□", "unknown": "?"}


def score(assessment):
    points = assessment.get("points", {})
    problems = []
    for name in points:
        if name not in POINTS:
            problems.append(f"unknown point '{name}'")
    met = unknown = verified = 0
    segments = []
    for name in POINTS:
        p = points.get(name)
        if p is None:  # out of scope for this assessment
            segments.append("·")
            continue
        result, basis = p.get("result"), p.get("basis")
        if result not in RESULTS:
            problems.append(f"{name}: result must be one of {sorted(RESULTS)}")
            continue
        if basis not in BASES:
            problems.append(f"{name}: basis must be one of {sorted(BASES)}")
        if result == "met" and basis == "none":
            problems.append(f"{name}: 'met' needs basis verified or indicated")
        if result == "met":
            met += 1
            verified += basis == "verified"
        elif result == "unknown":
            unknown += 1
        segments.append(SEGMENT[result])
    in_scope = sum(1 for n in POINTS if n in points)
    low, high = met, met + unknown
    if unknown:
        headline = f"PB {low}–{high} (est.) · {verified} verified"
    else:
        headline = f"PB {low} (est.) · {verified} verified"
    if in_scope < len(POINTS):
        headline += f" · {in_scope} of 10 points assessed"
    return {
        "low": low, "high": high, "verified": verified, "unknown": unknown,
        "in_scope": in_scope, "headline": headline,
        "segments": " ".join(segments),
        "segment_key": "■ met  □ not met  ? unknown  · not assessed",
        "order": POINTS, "problems": problems,
    }


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        out = score(json.load(f))
    if "--json" in sys.argv:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print(out["headline"])
        print(out["segments"], "  (", ", ".join(POINTS), ")")
        for p in out["problems"]:
            print("WARNING:", p)
    sys.exit(1 if out["problems"] else 0)


if __name__ == "__main__":
    main()
