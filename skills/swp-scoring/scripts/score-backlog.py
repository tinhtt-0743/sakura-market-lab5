#!/usr/bin/env python3
"""Score a backlog YAML with SWP (Scope x Complexity), pick review samples,
apply human review overrides, convert to hours and emit an HTML report.

Usage: score-backlog.py BACKLOG.yaml REVIEW.yaml REPORT.html OUT.json
"""
import html
import json
import sys
from collections import OrderedDict
from pathlib import Path

import yaml

# SWP matrix: MATRIX[scope][complexity]
MATRIX = {
    1: {1: 1, 2: 1, 3: 2, 4: 3},
    2: {1: 1, 2: 2, 3: 3, 4: 5},
    3: {1: 2, 2: 3, 3: 5, 4: 8},
    4: {1: 3, 2: 5, 3: 8, 4: 13},
}
HOURS_PER_SWP = 2  # 1->2h, 2->4h, 3->6h, 5->10h, 8->16h


def swp(scope, complexity):
    return MATRIX[int(scope)][int(complexity)]


def sample_rules(task, value):
    """Return the list of sampling rules this task matches."""
    rules = []
    tracker, team = task.get("tracker"), task.get("team")
    if value >= 8:
        rules.append("R1 SWP 8+")
    if task.get("special") == "kannou" and task["complexity"] >= 3:
        rules.append("R2 完納奨励金 C≥3")
    if task["complexity"] == 4:
        rules.append("R3 C4")
    if (tracker == "testdesign" and task["scope"] >= 3) or (
        tracker == "documentation" and value >= 5) or (
        tracker == "devtask" and team == "frontend" and task["complexity"] >= 3):
        rules.append("R4 bất thường theo loại")
    if value == 1 and team == "backend":
        rules.append("R5 BE SWP 1")
    return rules


def load_review(path):
    p = Path(path)
    if not p.exists():
        return None
    return yaml.safe_load(p.read_text(encoding="utf-8")) or {}


def main(backlog_path, review_path, report_path, out_path):
    backlog = yaml.safe_load(Path(backlog_path).read_text(encoding="utf-8"))
    review = load_review(review_path)
    samples, errors = OrderedDict(), []
    epics_out = []

    for epic in backlog["epics"]:
        e_out = {k: v for k, v in epic.items() if k != "stories"}
        e_out["stories"], e_swp, e_hours, e_count = [], 0, 0, 0
        for story in epic["stories"]:
            s_out = {k: v for k, v in story.items() if k != "tasks"}
            s_out["tasks"], s_swp = [], 0
            for task in story["tasks"]:
                t = dict(task)
                t["swp_skill"] = swp(t["scope"], t["complexity"])
                rules = sample_rules(t, t["swp_skill"])
                rv = (review or {}).get(t["key"]) or {}
                fs = rv.get("final_scope", t["scope"])
                fc = rv.get("final_complexity", t["complexity"])
                t["swp"] = swp(fs, fc)
                t["final_scope"], t["final_complexity"] = fs, fc
                t["review_reason"] = rv.get("reason", "")
                if t["swp"] >= 13:
                    errors.append(f"{t['key']} SWP 13 — phải tách task")
                t["hours"] = t["swp"] * HOURS_PER_SWP
                if rules:
                    samples[t["key"]] = (t, rules)
                s_out["tasks"].append(t)
                s_swp += t["swp"]
            s_out["swp"], s_out["hours"] = s_swp, s_swp * HOURS_PER_SWP
            e_out["stories"].append(s_out)
            e_swp += s_swp
            e_count += 1 + len(s_out["tasks"])
        e_out["swp"], e_out["hours"] = e_swp, e_swp * HOURS_PER_SWP
        e_out["issue_count"] = e_count + 1
        epics_out.append(e_out)

    # First run: write review skeleton for sampled tasks only.
    if review is None:
        skeleton = {k: {"skill": f"S{t['scope']}×C{t['complexity']}={t['swp_skill']}",
                        "rules": r, "final_scope": t["scope"],
                        "final_complexity": t["complexity"], "reason": ""}
                    for k, (t, r) in samples.items()}
        Path(review_path).write_text(
            yaml.safe_dump(skeleton, allow_unicode=True, sort_keys=False), encoding="utf-8")
        print(f"review skeleton written: {review_path} ({len(skeleton)} samples)")

    result = {"milestones": backlog.get("milestones", []), "epics": epics_out,
              "hours_per_swp": HOURS_PER_SWP}
    Path(out_path).write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    Path(report_path).parent.mkdir(parents=True, exist_ok=True)
    Path(report_path).write_text(render_html(epics_out, samples, errors), encoding="utf-8")
    total = sum(e["swp"] for e in epics_out)
    print(f"epics={len(epics_out)} total_swp={total} hours={total * HOURS_PER_SWP} "
          f"samples={len(samples)} errors={len(errors)}")
    for e in errors:
        print("ERROR", e)
    return 1 if errors else 0


def esc(v):
    return html.escape(str(v))


def render_html(epics, samples, errors):
    rows_matrix = "".join(
        f"<tr><th>S{s}</th>" + "".join(f"<td>{MATRIX[s][c]}</td>" for c in range(1, 5)) + "</tr>"
        for s in range(1, 5))
    rows_epic = "".join(
        f"<tr><td>{esc(e['key'])}</td><td>{esc(e['title'])}</td><td>{e['issue_count']}</td>"
        f"<td>{e['swp']}</td><td>{e['hours']}</td></tr>" for e in epics)
    rows_sample = ""
    for key, (t, rules) in samples.items():
        changed = (t["final_scope"], t["final_complexity"]) != (t["scope"], t["complexity"])
        final = f"S{t['final_scope']}×C{t['final_complexity']}={t['swp']}"
        rows_sample += (
            f"<tr class=\"{'chg' if changed else ''}\"><td>{esc(key)}</td><td>{esc(t['title'])}</td>"
            f"<td>{esc(', '.join(rules))}</td><td>S{t['scope']}×C{t['complexity']}={t['swp_skill']}</td>"
            f"<td>{final}</td><td>{esc(t['review_reason'] or '—')}</td></tr>")
    rows_all = ""
    for e in epics:
        for s in e["stories"]:
            for t in s["tasks"]:
                rows_all += (f"<tr><td>{esc(t['key'])}</td><td>{esc(t['title'])}</td>"
                             f"<td>{esc(t.get('role', ''))}</td><td>S{t['final_scope']}×C{t['final_complexity']}</td>"
                             f"<td>{t['swp']}</td><td>{t['hours']}</td><td>{esc(t.get('why', ''))}</td></tr>")
    total = sum(e["swp"] for e in epics)
    err = "".join(f"<li>{esc(x)}</li>" for x in errors) or "<li>Không có</li>"
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8">
<title>SWP report — 運営支援システム LAB-5</title>
<style>body{{font-family:'Noto Sans JP',sans-serif;margin:24px;color:#222}}table{{border-collapse:collapse;margin:8px 0 24px}}
td,th{{border:1px solid #ccc;padding:4px 8px;font-size:13px;vertical-align:top}}th{{background:#f3f3f3}}
tr.chg{{background:#fff4d6}}h1{{font-size:22px}}h2{{font-size:17px;border-left:4px solid #f22;padding-left:8px}}</style></head><body>
<h1>Báo cáo chấm SWP — backlog LAB-5</h1>
<p>Tổng SWP đã review: <b>{total}</b> · Tổng giờ: <b>{total * HOURS_PER_SWP}h</b> · Quy đổi: {HOURS_PER_SWP}h/SWP</p>
<h2>1. Ma trận Scope × Complexity</h2><table><tr><th></th><th>C1</th><th>C2</th><th>C3</th><th>C4</th></tr>{rows_matrix}</table>
<h2>2. Issue mẫu skill chọn để kiểm ({len(samples)})</h2>
<p>Dòng tô vàng là issue người review đã sửa điểm.</p>
<table><tr><th>Key</th><th>Issue</th><th>Luật chọn</th><th>Skill chấm</th><th>Chốt</th><th>Lý do</th></tr>{rows_sample}</table>
<h2>3. Tổng theo epic</h2><table><tr><th>Epic</th><th>Tên</th><th>Số issue</th><th>SWP</th><th>Giờ</th></tr>{rows_epic}</table>
<h2>4. Lỗi chặn</h2><ul>{err}</ul>
<h2>5. Toàn bộ task lá</h2><table><tr><th>Key</th><th>Task</th><th>Role</th><th>Điểm</th><th>SWP</th><th>Giờ</th><th>Căn cứ</th></tr>{rows_all}</table>
</body></html>"""


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
