#!/usr/bin/env python3
"""Assign every leaf task to a sprint (Target Version) and an assumed owner,
respecting dependencies and per-person capacity. Writes backlog/sprint-plan.json."""
import json
from datetime import date, timedelta

from github_api_helpers import ROOT, iter_tasks

SPRINT1_START = date(2026, 11, 30)  # Monday; 2-week sprints, 10 working days
SPRINT_DAYS = 14
HOURS_PER_DAY = 6  # productive hours per person-day
TEAM = {  # assumed owner -> (role, capacity hours per sprint)
    "BE1": ("BE", 60), "BE2": ("BE", 60), "FE1": ("FE", 60), "FE2": ("FE", 60),
    "QA1": ("QA", 60), "INF1": ("INFRA", 30), "BrSE1": ("BrSE", 30),
}
PRIORITY = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3}


def workdays(start, n):
    """Return the date n working days after start (n=0 -> start itself)."""
    d, left = start, n
    while d.weekday() >= 5:
        d += timedelta(days=1)
    while left > 0:
        d += timedelta(days=1)
        if d.weekday() < 5:
            left -= 1
    return d


def topo_order(tasks):
    order, seen = [], set()

    def visit(key, stack=()):
        if key in seen:
            return
        if key in stack:
            raise SystemExit(f"dependency cycle at {key}")
        for dep in tasks[key].get("depends_on") or []:
            visit(dep, stack + (key,))
        seen.add(key)
        order.append(key)

    # Milestone first (R1 before R2...), then priority: a PL plans release by release.
    for key in sorted(tasks, key=lambda k: (tasks[k]["_milestone"], PRIORITY.get(tasks[k].get("priority"), 2), k)):
        visit(key)
    return order


def main():
    scored = json.loads((ROOT / "backlog" / "backlog-scored.json").read_text(encoding="utf-8"))
    tasks = {}
    for epic, _, t in iter_tasks(scored):
        tasks[t["key"]] = {**t, "_milestone": epic["milestone"]}
    used, cursor_h = {}, {}  # (sprint, person) -> hours booked / timeline cursor
    plan = {}
    for key in topo_order(tasks):
        t = tasks[key]
        people = [p for p, (role, _) in TEAM.items() if role == t.get("role")] or ["BrSE1"]
        sprint = max([plan[d]["sprint"] for d in t.get("depends_on") or []] or [1])
        while True:
            # Earliest day this task can start in `sprint`: after same-sprint deps finish.
            dep_due = max([plan[d]["due_offset"] for d in t.get("depends_on") or []
                           if plan[d]["sprint"] == sprint] or [-1])
            free = []
            for p in people:
                booked = used.get((sprint, p), 0)  # capacity consumed (h)
                cursor = cursor_h.get((sprint, p), 0)  # person's timeline position (h)
                start_h = max(cursor, (dep_due + 1) * HOURS_PER_DAY)
                end_h = start_h + t["hours"]
                if booked + t["hours"] <= TEAM[p][1] and end_h <= 10 * HOURS_PER_DAY:
                    free.append((start_h, booked, p, end_h))
            if free:
                start_h, booked, person, end_h = min(free)
                break
            sprint += 1  # no capacity or would overrun the sprint -> next sprint
        start_off, due_off = start_h // HOURS_PER_DAY, (end_h - 1) // HOURS_PER_DAY
        used[(sprint, person)] = booked + t["hours"]
        cursor_h[(sprint, person)] = end_h
        s0 = SPRINT1_START + timedelta(days=SPRINT_DAYS * (sprint - 1))
        plan[key] = {"sprint": sprint, "owner": person, "due_offset": due_off,
                     "start": workdays(s0, start_off).isoformat(), "due": workdays(s0, due_off).isoformat()}
    sprints = sorted({v["sprint"] for v in plan.values()})
    out = {"sprint1_start": SPRINT1_START.isoformat(), "sprint_days": SPRINT_DAYS,
           "sprints": [{"n": n, "start": (SPRINT1_START + timedelta(days=SPRINT_DAYS * (n - 1))).isoformat(),
                        "swp": sum(tasks[k]["swp"] for k, v in plan.items() if v["sprint"] == n),
                        "hours": sum(tasks[k]["hours"] for k, v in plan.items() if v["sprint"] == n)}
                       for n in sprints],
           "tasks": plan}
    (ROOT / "backlog" / "sprint-plan.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for s in out["sprints"]:
        print(f"Sprint {s['n']} start {s['start']} swp={s['swp']} hours={s['hours']}")


if __name__ == "__main__":
    main()
