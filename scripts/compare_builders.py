#!/usr/bin/env python3
"""Compare NUNI vs AI builder findings from a run and print a scored summary.

Usage:
    python3 scripts/compare_builders.py [findings/run-YYYY-MM-DD.jsonl]

If no file specified, uses the most recent run file.
"""

import json
import sys
from collections import Counter
from pathlib import Path

FINDINGS_DIR = Path(__file__).resolve().parent.parent / "findings"

SEVERITY_WEIGHT = {"P0": 10, "P1": 5, "P2": 2, "P3": 1, "—": 0}


def load_findings(path: Path) -> list[dict]:
    rows = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def score_builder(findings: list[dict], builder: str) -> dict:
    relevant = [f for f in findings if f.get("builder") in (builder, "both")]
    total = len(relevant)
    if total == 0:
        return {"builder": builder, "total": 0, "pass": 0, "fail": 0, "blocked": 0, "score": 0}

    statuses = Counter(f["status"] for f in relevant)
    severity_score = sum(
        SEVERITY_WEIGHT.get(f.get("severity", "—"), 0)
        for f in relevant
        if f["status"] in ("fail", "blocked")
    )

    pass_rate = statuses.get("pass", 0) / total if total > 0 else 0

    return {
        "builder": builder,
        "total": total,
        "pass": statuses.get("pass", 0),
        "fail": statuses.get("fail", 0),
        "blocked": statuses.get("blocked", 0),
        "pass_rate": round(pass_rate * 100, 1),
        "severity_score": severity_score,
        "top_issues": [
            {"title": f["title"], "severity": f["severity"], "stage": f["stage"]}
            for f in relevant
            if f["status"] in ("fail", "blocked")
        ][:10],
    }


def main() -> None:
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
    else:
        files = sorted(FINDINGS_DIR.glob("run-*.jsonl"))
        if not files:
            print("No findings files found in findings/", file=sys.stderr)
            sys.exit(1)
        path = files[-1]

    print(f"Analyzing: {path.name}\n")
    findings = load_findings(path)
    print(f"Total findings: {len(findings)}\n")

    for builder in ("nuni", "ai"):
        result = score_builder(findings, builder)
        print(f"{'='*50}")
        print(f"Builder: {result['builder'].upper()}")
        print(f"{'='*50}")
        print(f"  Steps tested:  {result['total']}")
        print(f"  Pass:          {result['pass']} ({result.get('pass_rate', 0)}%)")
        print(f"  Fail:          {result['fail']}")
        print(f"  Blocked:       {result['blocked']}")
        print(f"  Severity score: {result['severity_score']} (lower is better)")
        if result["top_issues"]:
            print(f"\n  Top issues:")
            for issue in result["top_issues"]:
                print(f"    [{issue['severity']}] Stage {issue['stage']}: {issue['title']}")
        print()

    nuni = score_builder(findings, "nuni")
    ai = score_builder(findings, "ai")
    print(f"{'='*50}")
    print("COMPARISON VERDICT")
    print(f"{'='*50}")
    if nuni.get("pass_rate", 0) > ai.get("pass_rate", 0):
        print(f"  NUNI wins on pass rate: {nuni['pass_rate']}% vs {ai['pass_rate']}%")
    elif ai.get("pass_rate", 0) > nuni.get("pass_rate", 0):
        print(f"  AI wins on pass rate: {ai['pass_rate']}% vs {nuni['pass_rate']}%")
    else:
        print(f"  Tied on pass rate: {nuni.get('pass_rate', 0)}%")

    if nuni["severity_score"] < ai["severity_score"]:
        print(f"  NUNI has fewer severe issues: {nuni['severity_score']} vs {ai['severity_score']}")
    elif ai["severity_score"] < nuni["severity_score"]:
        print(f"  AI has fewer severe issues: {ai['severity_score']} vs {nuni['severity_score']}")
    else:
        print(f"  Tied on severity: {nuni['severity_score']}")


if __name__ == "__main__":
    main()
