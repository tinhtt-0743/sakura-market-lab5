#!/usr/bin/env python3
"""Create labels, milestones, issues (Epic -> Story -> Task) and sub-issue links
from backlog/backlog-scored.json, following the Sun* GitHub Project Guideline.
Idempotent: everything created is recorded in backlog/github-state.json."""
import json
import sys
import time

from github_api_helpers import OWNER, REPO, ROOT, gh, iter_tasks, load_state, rest, save_state

BASE = f"/repos/{OWNER}/{REPO}"
LABELS = {  # name: (color, description) — tracker labels from the guideline
    "type:epic": ("3E4B9E", "Epic"), "type:story": ("1D76DB", "Story"),
    "type:devtask": ("0E8A16", "Dev Task"), "type:testdesign": ("D93F0B", "Test Design"),
    "type:testexecution": ("E99695", "Test Execution"), "type:documentation": ("C5DEF5", "Documentation"),
    "type:investigation": ("FBCA04", "Investigation"), "type:qabug": ("B60205", "QA Bug"),
    "team:backend": ("5319E7", "Backend"), "team:frontend": ("BFD4F2", "Frontend"),
    "team:infrastructure": ("006B75", "Infrastructure"), "doctype:spec": ("C2E0C6", "Spec document"),
    "constraint:完納奨励金": ("FF2200", "Ràng buộc đặc thù đề Product A: 完納奨励金"),
    "constraint:相対取引": ("F9D0C4", "Rule nghiệp vụ 相対取引 quyết định cách tách task"),
}
TRACKER_NAME = {"devtask": "Dev Task", "testdesign": "Test Design",
                "documentation": "Documentation", "investigation": "Investigation"}
SPECIAL_LABEL = {"kannou": "constraint:完納奨励金", "aitai": "constraint:相対取引"}


def ensure_labels():
    for name, (color, desc) in LABELS.items():
        gh(["label", "create", name, "--repo", f"{OWNER}/{REPO}", "--color", color,
            "--description", desc, "--force"])


def ensure_milestones(scored, state):
    for m in scored["milestones"]:
        if m["key"] in state["milestones"]:
            continue
        res = rest("POST", f"{BASE}/milestones", {"title": m["title"], "description": m.get("description", "")})
        state["milestones"][m["key"]] = res["number"]
        save_state(state)


def spec_line(item):
    return "、".join(item.get("spec") or []) or "—"


def task_body(task, state):
    deps = [f"#{state['issues'][d]['number']}" if d in state["issues"] else d
            for d in task.get("depends_on") or []]
    team = f" / team:{task['team']}" if task.get("team") else ""
    return (f"**Key**: `{task['key']}`　**想定ロール**: {task.get('role', '-')}　**優先度**: {task.get('priority', '-')}\n"
            f"**種別**: {TRACKER_NAME[task['tracker']]}{team}\n"
            f"**SWP（レビュー済）**: {task['swp']}（Scope {task['final_scope']} × Complexity {task['final_complexity']}）"
            f"　**見積時間**: {task['hours']}h\n"
            f"**根拠**: {task.get('why', '')}\n**依存**: {', '.join(deps) or 'なし'}\n"
            f"**仕様**: {spec_line(task)}\n\n---\n{task.get('body', '')}\n")


def parent_body(item, kind):
    return (f"**Key**: `{item['key']}`　**種別**: {kind}\n"
            f"**SWP 合計**: {item['swp']}　**見積時間合計**: {item['hours']}h\n"
            f"**仕様**: {spec_line(item)}\n\n---\n{item.get('body', '')}\n")


def create_issue(state, key, title, body, labels, milestone):
    if key in state["issues"]:
        return state["issues"][key]
    res = rest("POST", f"{BASE}/issues", {"title": title, "body": body, "labels": labels,
                                         "milestone": milestone, "assignees": [OWNER]})
    state["issues"][key] = {"number": res["number"], "id": res["id"], "node_id": res["node_id"]}
    save_state(state)
    time.sleep(1.2)  # stay under the content-creation secondary rate limit
    return state["issues"][key]


def link_sub(state, parent_key, child_key):
    pair = f"{parent_key}>{child_key}"
    if pair in state["subs"]:
        return
    parent = state["issues"][parent_key]["number"]
    rest("POST", f"{BASE}/issues/{parent}/sub_issues", {"sub_issue_id": state["issues"][child_key]["id"]})
    state["subs"].append(pair)
    save_state(state)
    time.sleep(0.5)


def main():
    scored = json.loads((ROOT / "backlog" / "backlog-scored.json").read_text(encoding="utf-8"))
    state = load_state()
    ensure_labels()
    ensure_milestones(scored, state)
    for epic in scored["epics"]:
        ms = state["milestones"][epic["milestone"]]
        create_issue(state, epic["key"], epic["title"], parent_body(epic, "Epic"), ["type:epic"], ms)
        for story in epic["stories"]:
            create_issue(state, story["key"], story["title"], parent_body(story, "Story"), ["type:story"], ms)
            link_sub(state, epic["key"], story["key"])
            for task in story["tasks"]:
                labels = [f"type:{task['tracker']}"]
                if task.get("team"):
                    labels.append(f"team:{task['team']}")
                if task["tracker"] == "documentation":
                    labels.append("doctype:spec")
                if task.get("special"):
                    labels.append(SPECIAL_LABEL[task["special"]])
                create_issue(state, task["key"], task["title"], task_body(task, state), labels, ms)
                link_sub(state, story["key"], task["key"])
        print(f"done epic {epic['key']}", flush=True)
    # Second pass: rewrite bodies whose dependencies were created later (keys -> #numbers).
    for _, _, task in iter_tasks(scored):
        if task.get("depends_on") and not state["issues"][task["key"]].get("deps_fixed"):
            rest("PATCH", f"{BASE}/issues/{state['issues'][task['key']]['number']}", {"body": task_body(task, state)})
            state["issues"][task["key"]]["deps_fixed"] = True
            save_state(state)
            time.sleep(0.8)
    print(f"issues={len(state['issues'])} sub-links={len(state['subs'])}")


if __name__ == "__main__":
    sys.exit(main())
