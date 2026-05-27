#!/usr/bin/env python3
"""Generate an HTML report from JSONL findings and screenshots.

Usage:
    python3 scripts/build_report.py [findings/run-YYYY-MM-DD.jsonl]

Output: reports/run-YYYY-MM-DD.html
"""

import hashlib
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

FINDINGS_DIR = Path(__file__).resolve().parent.parent / "findings"
REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"

SEVERITY_ORDER = {"P0": 0, "P1": 1, "P2": 2, "P3": 3, "—": 4}
SEVERITY_COLOR = {"P0": "#dc2626", "P1": "#ea580c", "P2": "#2563eb", "P3": "#6b7280", "—": "#9ca3af"}
STATUS_COLOR = {"pass": "#16a34a", "fail": "#dc2626", "blocked": "#ea580c"}


def load_findings(path: Path) -> list[dict]:
    rows = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def symptom_hash(finding: dict) -> str:
    key = f"{finding.get('stage', 0)}:{finding.get('title', '')}"
    return hashlib.sha256(key.encode()).hexdigest()[:12]


def dedupe_issues(findings: list[dict]) -> list[dict]:
    seen: dict[str, dict] = {}
    for f in findings:
        if f["status"] == "pass":
            continue
        h = symptom_hash(f)
        if h not in seen or SEVERITY_ORDER.get(f["severity"], 4) < SEVERITY_ORDER.get(seen[h]["severity"], 4):
            f["symptom_hash"] = h
            seen[h] = f
    return sorted(seen.values(), key=lambda x: SEVERITY_ORDER.get(x["severity"], 4))


def build_html(findings: list[dict], run_id: str) -> str:
    issues = dedupe_issues(findings)
    by_builder = defaultdict(list)
    for f in findings:
        by_builder[f.get("builder", "unknown")].append(f)

    status_counts = Counter(f["status"] for f in findings)
    sev_counts = Counter(f["severity"] for f in findings if f["status"] != "pass")

    nuni_pass = sum(1 for f in by_builder.get("nuni", []) if f["status"] == "pass")
    nuni_total = len(by_builder.get("nuni", []))
    ai_pass = sum(1 for f in by_builder.get("ai", []) if f["status"] == "pass")
    ai_total = len(by_builder.get("ai", []))

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AutoBuilder Report — {run_id}</title>
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    font-size: 10pt; color: #1a1a1a; background: #fff; line-height: 1.55;
    max-width: 1100px; margin: 0 auto; padding: 24px 32px; }}
  h1 {{ font-size: 18pt; margin-bottom: 6px; }}
  h2 {{ font-size: 13pt; margin: 24px 0 10px; border-bottom: 2px solid #1a1a1a; padding-bottom: 4px; }}
  h3 {{ font-size: 11pt; margin: 14px 0 6px; }}
  .subtitle {{ color: #555; font-style: italic; margin-bottom: 16px; font-size: 9pt; }}
  .kpi-row {{ display: flex; gap: 12px; flex-wrap: wrap; margin: 14px 0; }}
  .kpi {{ border: 1px solid #ccc; padding: 12px 16px; min-width: 120px; text-align: center; }}
  .kpi .v {{ font-size: 20pt; font-weight: 700; }}
  .kpi .l {{ font-size: 8pt; color: #555; text-transform: uppercase; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 9pt; margin-top: 8px; }}
  th, td {{ border: 1px solid #bfbfbf; padding: 6px 8px; vertical-align: top; text-align: left; }}
  th {{ background: #e5e5e5; font-weight: 700; }}
  .badge {{ display: inline-block; padding: 2px 8px; border-radius: 3px; font-size: 8pt; font-weight: 700; color: #fff; }}
  .issue-card {{ border: 1px solid #d1d5db; margin: 10px 0; padding: 12px; }}
  .issue-card h3 {{ margin: 0 0 6px; }}
</style>
</head>
<body>
<h1>AutoBuilder Report — {run_id}</h1>
<p class="subtitle">Generated {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} · {len(findings)} findings · {len(issues)} unique issues</p>

<div class="kpi-row">
  <div class="kpi"><div class="v">{len(findings)}</div><div class="l">Total Steps</div></div>
  <div class="kpi"><div class="v" style="color:#16a34a">{status_counts.get('pass', 0)}</div><div class="l">Pass</div></div>
  <div class="kpi"><div class="v" style="color:#dc2626">{status_counts.get('fail', 0)}</div><div class="l">Fail</div></div>
  <div class="kpi"><div class="v" style="color:#ea580c">{status_counts.get('blocked', 0)}</div><div class="l">Blocked</div></div>
  <div class="kpi"><div class="v">{nuni_pass}/{nuni_total}</div><div class="l">NUNI Pass</div></div>
  <div class="kpi"><div class="v">{ai_pass}/{ai_total}</div><div class="l">AI Pass</div></div>
</div>

<h2>Severity Breakdown</h2>
<div class="kpi-row">
"""
    for sev in ["P0", "P1", "P2", "P3"]:
        color = SEVERITY_COLOR[sev]
        html += f'  <div class="kpi"><div class="v" style="color:{color}">{sev_counts.get(sev, 0)}</div><div class="l">{sev}</div></div>\n'

    html += """</div>

<h2>All Findings</h2>
<table>
<tr><th>#</th><th>Builder</th><th>Persona</th><th>Step</th><th>Stage</th><th>Status</th><th>Severity</th><th>Title</th></tr>
"""
    for i, f in enumerate(findings, 1):
        status_style = f'background:{STATUS_COLOR.get(f["status"], "#fff")};color:#fff' if f["status"] != "pass" else ""
        sev_style = f'background:{SEVERITY_COLOR.get(f["severity"], "#9ca3af")};color:#fff' if f["severity"] != "—" else ""
        html += f"""<tr>
  <td>{i}</td>
  <td>{f.get('builder', '?')}</td>
  <td>{f.get('persona', '?')}</td>
  <td><code>{f.get('step_id', '?')}</code></td>
  <td>{f.get('stage', '?')}</td>
  <td><span class="badge" style="{status_style}">{f['status']}</span></td>
  <td><span class="badge" style="{sev_style}">{f['severity']}</span></td>
  <td>{f['title']}</td>
</tr>
"""

    html += """</table>

<h2>Deduped Issues</h2>
"""
    for issue in issues:
        color = SEVERITY_COLOR.get(issue["severity"], "#6b7280")
        html += f"""<div class="issue-card">
  <h3><span class="badge" style="background:{color}">{issue['severity']}</span> {issue['title']}</h3>
  <p><strong>Builder:</strong> {issue.get('builder', '?')} · <strong>Stage:</strong> {issue.get('stage', '?')} · <strong>Persona:</strong> {issue.get('persona', '?')}</p>
  <p><strong>Expected:</strong> {issue.get('expected', '—')}</p>
  <p><strong>Observed:</strong> {issue.get('observed', '—')}</p>
"""
        if issue.get("evidence", {}).get("screenshot"):
            html += f'  <p><strong>Screenshot:</strong> <code>{issue["evidence"]["screenshot"]}</code></p>\n'
        html += "</div>\n"

    html += """
<h2>Guardrails</h2>
<ul>
  <li>All campaigns saved as drafts only — never activated, scheduled, or published</li>
  <li>Test emails sent only to the specified test address</li>
  <li>No production audience modified</li>
  <li>Credentials not included in this report</li>
</ul>

</body>
</html>
"""
    return html


def main() -> None:
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
    else:
        files = sorted(FINDINGS_DIR.glob("run-*.jsonl"))
        if not files:
            print("No findings files found.", file=sys.stderr)
            sys.exit(1)
        path = files[-1]

    findings = load_findings(path)
    run_id = path.stem.replace("run-", "")

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = REPORTS_DIR / f"run-{run_id}.html"
    out_path.write_text(build_html(findings, run_id), encoding="utf-8")
    print(f"Report: {out_path}")


if __name__ == "__main__":
    main()
