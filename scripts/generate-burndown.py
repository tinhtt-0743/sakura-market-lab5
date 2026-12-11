#!/usr/bin/env python3
"""Build the Sprint 1 burndown (remaining SWP per working day, ideal vs actual) as SVG
plus a markdown table, from sprint-plan.json + sprint1-simulation.yaml."""
import json
from datetime import date, timedelta

import yaml

from github_api_helpers import ROOT, iter_tasks


def sprint_days(start):
    days, d = [], date.fromisoformat(start)
    while len(days) < 10:
        if d.weekday() < 5:
            days.append(d)
        d += timedelta(days=1)
    return days


def main():
    scored = json.loads((ROOT / "backlog" / "backlog-scored.json").read_text(encoding="utf-8"))
    plan = json.loads((ROOT / "backlog" / "sprint-plan.json").read_text(encoding="utf-8"))
    sim = yaml.safe_load((ROOT / "backlog" / "sprint1-simulation.yaml").read_text(encoding="utf-8")) or {}
    tasks = {t["key"]: t for _, _, t in iter_tasks(scored)}
    in_sprint = [k for k, v in plan["tasks"].items() if v["sprint"] == 1]
    days = sprint_days(plan["sprint1_start"])
    total = sum(tasks[k]["swp"] for k in in_sprint)
    planned_by_due = []  # plan line: remaining if every task closed on its planned due date
    actual = []
    for d in days:
        planned_by_due.append(total - sum(tasks[k]["swp"] for k in in_sprint
                                          if date.fromisoformat(plan["tasks"][k]["due"]) <= d))
        actual.append(total - sum(tasks[k]["swp"] for k in in_sprint
                                  if sim.get(k, {}).get("closed_on") and date.fromisoformat(str(sim[k]["closed_on"])) <= d))
    ideal = [round(total - total * (i + 1) / len(days), 1) for i in range(len(days))]

    w, h, pad = 760, 380, 50
    sx = lambda i: pad + i * (w - 2 * pad) / len(days)  # i=0 is sprint start (before day 1)
    sy = lambda v: h - pad - v * (h - 2 * pad) / total

    def line(vals, color, dash=""):
        pts = " ".join(f"{sx(i):.0f},{sy(v):.0f}" for i, v in enumerate([total] + vals))
        return f'<polyline fill="none" stroke="{color}" stroke-width="2.5" {dash} points="{pts}"/>'

    labels = "".join(f'<text x="{sx(i + 1):.0f}" y="{h - pad + 18}" font-size="11" text-anchor="middle">{d:%m/%d}</text>'
                     for i, d in enumerate(days))
    ticks = "".join(f'<text x="{pad - 8}" y="{sy(v) + 4:.0f}" font-size="11" text-anchor="end">{v}</text>'
                    f'<line x1="{pad}" x2="{w - pad}" y1="{sy(v):.0f}" y2="{sy(v):.0f}" stroke="#eee"/>'
                    for v in range(0, total + 1, max(1, total // 6)))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" font-family="sans-serif">'
           f'<rect width="100%" height="100%" fill="#fff"/>{ticks}{labels}'
           f'<text x="{w / 2}" y="22" font-size="15" text-anchor="middle">Sprint 1 Burndown（残 SWP）</text>'
           + line(ideal, "#999", 'stroke-dasharray="6 4"') + line(planned_by_due, "#1D76DB", 'stroke-dasharray="2 3"')
           + line(actual, "#FF2200") +
           f'<text x="{w - pad - 150}" y="45" font-size="12" fill="#999">— 理想線</text>'
           f'<text x="{w - pad - 150}" y="62" font-size="12" fill="#1D76DB">… 計画（期日ベース）</text>'
           f'<text x="{w - pad - 150}" y="79" font-size="12" fill="#FF2200">— 実績</text></svg>')
    (ROOT / "reports").mkdir(exist_ok=True)
    (ROOT / "reports" / "sprint1-burndown.svg").write_text(svg, encoding="utf-8")
    rows = "\n".join(f"| {d:%m/%d} | {ideal[i]} | {planned_by_due[i]} | {actual[i]} |" for i, d in enumerate(days))
    table = f"| 日付 | 理想 | 計画 | 実績 |\n|---|---|---|---|\n| 開始 | {total} | {total} | {total} |\n{rows}\n"
    (ROOT / "reports" / "sprint1-burndown-table.md").write_text(table, encoding="utf-8")
    print(table)


if __name__ == "__main__":
    main()
