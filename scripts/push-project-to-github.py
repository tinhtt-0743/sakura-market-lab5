#!/usr/bin/env python3
"""Create the public GitHub Project (v2) with the guideline's default fields, add every
issue, and fill Status / Target Version / Priority / Estimated time / Spent time /
Start-Due Date / Story Point (= reviewed SWP) / 想定担当. Needs the `project` token scope."""
import json
import time

import yaml

from github_api_helpers import OWNER, REPO, ROOT, graphql, iter_tasks, load_state, rest, save_state
from status_rollup import epic_status, story_status, task_status

TITLE = "運営支援システム LAB-5 Backlog"
STATUSES = ["New", "Issued Dev Task", "Investigated & Estimated", "In Progress", "In Review",
            "Technical Review Failed", "QA Testing", "QA Testing Failed", "QA Testing Passed",
            "UAT In Progress", "UAT Testing Failed", "UAT Testing Passed", "Ready for Delivery", "Closed"]
COLORS = ["GRAY", "BLUE", "BLUE", "YELLOW", "ORANGE", "RED", "PURPLE", "RED", "GREEN",
          "PURPLE", "RED", "GREEN", "GREEN", "GREEN"]
PRIORITIES = ["Critical", "High", "Medium", "Low"]
OWNERS = ["BE1", "BE2", "FE1", "FE2", "QA1", "INF1", "BrSE1"]


def opts(names, colors=None):
    return [{"name": n, "color": (colors or ["GRAY"] * len(names))[i], "description": ""}
            for i, n in enumerate(names)]


def ensure_project(state, plan):
    p = state["project"]
    if "id" not in p:
        owner_id = graphql("query($l:String!){user(login:$l){id}}", l=OWNER)["user"]["id"]
        proj = graphql("mutation($o:ID!,$t:String!){createProjectV2(input:{ownerId:$o,title:$t})"
                       "{projectV2{id number url}}}", o=owner_id, t=TITLE)["createProjectV2"]["projectV2"]
        p.update(proj)
        save_state(state)
    repo_id = rest("GET", f"/repos/{OWNER}/{REPO}")["node_id"]
    graphql("mutation($p:ID!,$r:ID!){linkProjectV2ToRepository(input:{projectId:$p,repositoryId:$r}){clientMutationId}}",
            p=p["id"], r=repo_id)
    graphql("mutation($p:ID!,$d:String!){updateProjectV2(input:{projectId:$p,public:true,shortDescription:$d}){projectV2{public}}}",
            p=p["id"], d="LAB-5: Epic → Story → Task（Sun* GitHub Project Guideline 準拠）")
    if "fields" not in p:
        p["fields"] = create_fields(p["id"], plan)
        save_state(state)
    return p


def create_fields(pid, plan):
    q = "query($p:ID!){node(id:$p){... on ProjectV2{fields(first:50){nodes{... on ProjectV2FieldCommon{id name}}}}}}"
    status_id = next(f["id"] for f in graphql(q, p=pid)["node"]["fields"]["nodes"] if f.get("name") == "Status")
    graphql("mutation($f:ID!,$o:[ProjectV2SingleSelectFieldOptionInput!]){updateProjectV2Field(input:{fieldId:$f,singleSelectOptions:$o}){clientMutationId}}",
            f=status_id, o=opts(STATUSES, COLORS))
    mk = ("mutation($p:ID!,$n:String!,$t:ProjectV2CustomFieldType!,$o:[ProjectV2SingleSelectFieldOptionInput!],"
          "$i:ProjectV2IterationFieldConfigurationInput){createProjectV2Field(input:{projectId:$p,name:$n,dataType:$t,"
          "singleSelectOptions:$o,iterationConfiguration:$i}){projectV2Field{... on ProjectV2FieldCommon{id}}}}")
    iters = [{"title": f"Sprint {s['n']}", "startDate": s["start"], "duration": plan["sprint_days"]} for s in plan["sprints"]]
    specs = [("Target Version", "ITERATION", None, {"startDate": plan["sprint1_start"], "duration": plan["sprint_days"], "iterations": iters}),
             ("Priority", "SINGLE_SELECT", opts(PRIORITIES, ["RED", "ORANGE", "YELLOW", "GRAY"]), None),
             ("Estimated time", "NUMBER", None, None), ("Spent time", "NUMBER", None, None),
             ("Start Date", "DATE", None, None), ("Due Date", "DATE", None, None),
             ("Story Point", "NUMBER", None, None), ("想定担当", "SINGLE_SELECT", opts(OWNERS), None)]
    for name, typ, o, it in specs:
        graphql(mk, p=pid, n=name, t=typ, o=o, i=it)
    q2 = ("query($p:ID!){node(id:$p){... on ProjectV2{fields(first:50){nodes{"
          "... on ProjectV2FieldCommon{id name} ... on ProjectV2SingleSelectField{options{id name}}"
          "... on ProjectV2IterationField{configuration{iterations{id title}}}}}}}}")
    fields = {}
    for f in graphql(q2, p=pid)["node"]["fields"]["nodes"]:
        if not f.get("name"):
            continue
        entry = {"id": f["id"]}
        if f.get("options"):
            entry["options"] = {o["name"]: o["id"] for o in f["options"]}
        if f.get("configuration"):
            entry["options"] = {i["title"]: i["id"] for i in f["configuration"]["iterations"]}
        fields[f["name"]] = entry
    return fields


def set_values(project, item_id, values):
    """values: {field name: ("number"|"date"|"single"|"iter", v)} — one aliased mutation per item."""
    parts, f = [], project["fields"]
    for i, (name, (kind, v)) in enumerate(values.items()):
        if v is None:
            continue
        val = {"number": f"number:{v}", "date": f'date:"{v}"',
               "single": f'singleSelectOptionId:"{f[name]["options"][v]}"' if kind == "single" else "",
               "iter": f'iterationId:"{f[name]["options"][v]}"' if kind == "iter" else ""}[kind]
        parts.append(f'm{i}:updateProjectV2ItemFieldValue(input:{{projectId:"{project["id"]}",itemId:"{item_id}",'
                     f'fieldId:"{f[name]["id"]}",value:{{{val}}}}}){{clientMutationId}}')
    if parts:
        graphql("mutation{" + " ".join(parts) + "}")


def main():
    scored = json.loads((ROOT / "backlog" / "backlog-scored.json").read_text(encoding="utf-8"))
    plan = json.loads((ROOT / "backlog" / "sprint-plan.json").read_text(encoding="utf-8"))
    sim = yaml.safe_load((ROOT / "backlog" / "sprint1-simulation.yaml").read_text(encoding="utf-8")) or {}
    state = load_state()
    project = ensure_project(state, plan)
    items = state.setdefault("items", {})
    for epic in scored["epics"]:
        rows = []  # (key, values)
        for story in epic["stories"]:
            kids = []
            for task in story["tasks"]:
                tp, s = plan["tasks"][task["key"]], sim.get(task["key"], {})
                status = task_status(tp["sprint"], s)
                kids.append(status)
                rows.append((task["key"], {"Status": ("single", status), "Target Version": ("iter", f"Sprint {tp['sprint']}"),
                             "Priority": ("single", task.get("priority", "Medium")), "Estimated time": ("number", task["hours"]),
                             "Spent time": ("number", s.get("spent")), "Start Date": ("date", tp["start"]),
                             "Due Date": ("date", tp["due"]), "Story Point": ("number", task["swp"]),
                             "想定担当": ("single", tp["owner"])}))
            tps = [plan["tasks"][t["key"]] for t in story["tasks"]]
            story["_status"] = story_status(kids)
            rows.append((story["key"], {"Status": ("single", story["_status"]),
                         "Target Version": ("iter", f"Sprint {max(t['sprint'] for t in tps)}"),
                         "Estimated time": ("number", story["hours"]), "Story Point": ("number", story["swp"]),
                         "Start Date": ("date", min(t["start"] for t in tps)), "Due Date": ("date", max(t["due"] for t in tps)),
                         "想定担当": ("single", "BrSE1")}))
        rows.append((epic["key"], {"Status": ("single", epic_status([s["_status"] for s in epic["stories"]])),
                     "Estimated time": ("number", epic["hours"]), "Story Point": ("number", epic["swp"]),
                     "想定担当": ("single", "BrSE1")}))
        done = state.setdefault("items_done", [])
        for key, values in rows:
            if key in done:  # fields already written in an earlier run
                continue
            if key not in items:
                items[key] = graphql("mutation($p:ID!,$c:ID!){addProjectV2ItemById(input:{projectId:$p,contentId:$c}){item{id}}}",
                                     p=project["id"], c=state["issues"][key]["node_id"])["addProjectV2ItemById"]["item"]["id"]
                save_state(state)
            set_values(project, items[key], values)
            if values["Status"][1] == "Closed":
                rest("PATCH", f"/repos/{OWNER}/{REPO}/issues/{state['issues'][key]['number']}",
                     {"state": "closed", "state_reason": "completed"})
            done.append(key)
            save_state(state)
            time.sleep(0.4)
        print(f"project: epic {epic['key']} done", flush=True)
    print(project["url"])


if __name__ == "__main__":
    main()
