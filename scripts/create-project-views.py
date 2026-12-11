#!/usr/bin/env python3
"""Create the Project views recommended by the guideline (5.1.1): Board for daily scrum,
Table for control, Roadmap for epics/milestones, plus a filtered view for 完納奨励金."""
from github_api_helpers import OWNER, rest

BASE = f"/users/{OWNER}/projectsV2/1"


def main():
    f = {x["name"]: x["id"] for x in rest("GET", f"{BASE}/fields")}
    common = [f[n] for n in ["Title", "Assignees", "Status", "Labels", "Target Version", "Priority",
                              "Estimated time", "Spent time", "Story Point", "想定担当", "Due Date"]]
    tasks = "-label:type:epic -label:type:story"
    views = [
        {"name": "Sprint 1 Board", "layout": "board", "filter": f'target-version:"Sprint 1" {tasks}',
         "vertical_group_by": [f["Status"]], "visible_fields": common},
        {"name": "Backlog（マイルストーン別）", "layout": "table", "filter": "",
         "group_by": [f["Milestone"]], "visible_fields": common + [f["Parent issue"], f["Sub-issues progress"]],
         "sort_by": [[f["Target Version"], "asc"]]},
        {"name": "Sprint 別（タスク）", "layout": "table", "filter": tasks,
         "group_by": [f["Target Version"]], "visible_fields": common},
        {"name": "完納奨励金", "layout": "table", "filter": 'label:"constraint:完納奨励金"',
         "group_by": [f["Parent issue"]], "visible_fields": common},
        {"name": "Board 全体", "layout": "board", "filter": tasks,
         "vertical_group_by": [f["Status"]], "visible_fields": common},
        {"name": "Roadmap（Epic・Story）", "layout": "roadmap", "filter": "label:type:epic,type:story"},
    ]
    for v in views:
        res = rest("POST", f"{BASE}/views", {k: val for k, val in v.items() if val != ""})
        print("view", res.get("number"), res.get("name"), res.get("layout"))


if __name__ == "__main__":
    main()
