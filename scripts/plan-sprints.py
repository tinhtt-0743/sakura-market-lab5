#!/usr/bin/env python3
"""Assign every leaf task to a sprint (Target Version) and an assumed owner,
respecting dependencies and per-person capacity. Writes backlog/sprint-plan.json."""
import json
import re
from datetime import date, timedelta

from github_api_helpers import ROOT, iter_tasks

SPRINT1_START = date(2026, 11, 30)  # Monday; 2-week sprints, 10 working days
SPRINT_DAYS = 14
HOURS_PER_DAY = 6  # productive hours per person-day
TEAM = {  # assumed owner -> (role, capacity hours per sprint)
    "BE1": ("BE", 60), "BE2": ("BE", 60), "FE1": ("FE", 60), "FE2": ("FE", 60),
    "QA1": ("QA", 60), "INF1": ("INFRA", 30), "BrSE1": ("BrSE", 30),
}
# Non-working days of the (Vietnam-based) dev team. Tet 2027: mung 1 = 2027-02-06;
# office closure 02-04..02-10 is an assumption until the official calendar is published.
HOLIDAYS = {date(2027, 1, 1), date(2027, 2, 4), date(2027, 2, 5), date(2027, 2, 8),
            date(2027, 2, 9), date(2027, 2, 10)}
# Fallback when every primary owner is full in a sprint: FE devs write test design
# (QA1 reviews). Used only after QA1 has no room left.
SUPPORT = {"QA": ["FE1", "FE2"]}
PRIORITY = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3}


def workdays(start, n):
    """Return the date n working days after start (n=0 -> start itself)."""
    d, left = start, n
    while d.weekday() >= 5 or d in HOLIDAYS:
        d += timedelta(days=1)
    while left > 0:
        d += timedelta(days=1)
        if d.weekday() < 5 and d not in HOLIDAYS:
            left -= 1
    return d


def sprint_start(n):
    return SPRINT1_START + timedelta(days=SPRINT_DAYS * (n - 1))


def sprint_workdays(n):
    """Working days in sprint n (10 minus holidays on weekdays)."""
    s0 = sprint_start(n)
    return sum(1 for i in range(SPRINT_DAYS) if (s0 + timedelta(days=i)).weekday() < 5
               and s0 + timedelta(days=i) not in HOLIDAYS)


def load_carry_over():
    """Sprint 1 tasks not Closed in the simulation -> remaining hours booked at the start of Sprint 2."""
    path = ROOT / "backlog" / "sprint1-simulation.yaml"
    carry, done = {}, set()
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"(E\d\d-S\d\d-T\d\d): \{status: ([^,]+), spent: (\d+)", line)
        if m:
            done.add(m.group(1))
            if m.group(2) != "Closed":
                carry[m.group(1)] = int(m.group(3))
    return carry, done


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


def plan_all(tasks, carry, sprint1, carry_owner):
    used, cursor_h = {}, {}  # (sprint, person) -> hours booked / timeline cursor
    plan, eff = {}, {}  # eff: key -> (sprint, due_offset) the work really finishes in
    for key, person in carry_owner.items():  # carry-over goes first in the owner's Sprint 2
        rest = max(tasks[key]["hours"] - carry[key], 1)
        c0 = cursor_h.get((2, person), 0)
        used[(2, person)] = used.get((2, person), 0) + rest
        cursor_h[(2, person)] = c0 + rest
    for key in topo_order(tasks):
        t = tasks[key]
        primary = [p for p, (role, _) in TEAM.items() if role == t.get("role")] or ["BrSE1"]
        deps = t.get("depends_on") or []
        # Inside the fixed Sprint 1 use the original schedule; later work waits for carry-over.
        dep_at = (lambda d: (plan[d]["sprint"], plan[d]["due_offset"])) if key in sprint1 else (lambda d: eff[d])
        sprint = max([dep_at(d)[0] for d in deps] + [1 if key in sprint1 else 2])
        while True:
            # Earliest day this task can start in `sprint`: after same-sprint deps finish.
            dep_due = max([dep_at(d)[1] for d in deps if dep_at(d)[0] == sprint] or [-1])
            cap_h = sprint_workdays(sprint) * HOURS_PER_DAY
            free = []
            for p in primary:
                booked = used.get((sprint, p), 0)  # capacity consumed (h)
                cursor = cursor_h.get((sprint, p), 0)  # person's timeline position (h)
                start_h = max(cursor, (dep_due + 1) * HOURS_PER_DAY)
                end_h = start_h + t["hours"]
                cap = TEAM[p][1] * sprint_workdays(sprint) // 10  # capacity shrinks with holidays
                if booked + t["hours"] <= cap and end_h <= cap_h:
                    free.append((start_h, booked, p, end_h))
            if not free:
                for p in SUPPORT.get(t.get("role"), []):
                    booked, cursor = used.get((sprint, p), 0), cursor_h.get((sprint, p), 0)
                    start_h = max(cursor, (dep_due + 1) * HOURS_PER_DAY)
                    end_h = start_h + t["hours"]
                    cap = TEAM[p][1] * sprint_workdays(sprint) // 10
                    if booked + t["hours"] <= cap and end_h <= cap_h:
                        free.append((start_h, booked, p, end_h))
            if free:
                start_h, booked, person, end_h = min(free)
                break
            sprint += 1  # no capacity or would overrun the sprint -> next sprint
        start_off, due_off = start_h // HOURS_PER_DAY, (end_h - 1) // HOURS_PER_DAY
        used[(sprint, person)] = booked + t["hours"]
        cursor_h[(sprint, person)] = end_h
        s0 = sprint_start(sprint)
        plan[key] = {"sprint": sprint, "owner": person, "due_offset": due_off,
                     "start": workdays(s0, start_off).isoformat(), "due": workdays(s0, due_off).isoformat()}
        eff[key] = (sprint, due_off)
        if key in carry and sprint == 1:
            # Unfinished in Sprint 1: Target Version stays Sprint 1 (report snapshot), but the
            # remaining hours occupy the owner's Sprint 2 from day 0 and dependents wait for it.
            rest = max(t["hours"] - carry[key], 1)
            if key in carry_owner:  # booked up front; finishes after earlier carry of the same owner
                prior = sum(max(tasks[k]["hours"] - carry[k], 1) for k in carry_owner
                            if carry_owner[k] == person and k <= key)
                d2 = (prior - 1) // HOURS_PER_DAY
            else:
                d2 = (rest - 1) // HOURS_PER_DAY
            eff[key] = (2, d2)
            plan[key].update(carry_to=2, carry_hours=rest, due=workdays(sprint_start(2), d2).isoformat())
    return plan


def main():
    scored = json.loads((ROOT / "backlog" / "backlog-scored.json").read_text(encoding="utf-8"))
    tasks = {}
    for epic, _, t in iter_tasks(scored):
        tasks[t["key"]] = {**t, "_milestone": epic["milestone"]}
    carry, sprint1 = load_carry_over()  # Sprint 1 already ran: its membership is fixed
    first = plan_all(tasks, carry, sprint1, {})  # pass 1: learn who owns each carry-over task
    plan = plan_all(tasks, carry, sprint1, {k: first[k]["owner"] for k in carry})
    sprints = sorted({v["sprint"] for v in plan.values()})
    out = {"sprint1_start": SPRINT1_START.isoformat(), "sprint_days": SPRINT_DAYS,
           "holidays": sorted(d.isoformat() for d in HOLIDAYS),
           "sprints": [{"n": n, "start": sprint_start(n).isoformat(), "workdays": sprint_workdays(n),
                        "swp": sum(tasks[k]["swp"] for k, v in plan.items() if v["sprint"] == n),
                        "hours": sum(tasks[k]["hours"] for k, v in plan.items() if v["sprint"] == n)}
                       for n in sprints],
           "tasks": plan}
    (ROOT / "backlog" / "sprint-plan.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for s in out["sprints"]:
        print(f"Sprint {s['n']} start {s['start']} wd={s['workdays']} swp={s['swp']} hours={s['hours']}")


if __name__ == "__main__":
    main()
