"""Thin wrappers around the `gh` CLI plus a JSON state file so every push step is idempotent."""
import json
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE_PATH = ROOT / "backlog" / "github-state.json"
OWNER = "tinhtt-0743"
REPO = "sakura-market-lab5"


def load_state():
    if STATE_PATH.exists():
        return json.loads(STATE_PATH.read_text(encoding="utf-8"))
    return {"milestones": {}, "issues": {}, "subs": [], "project": {}}


def save_state(state):
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")


def gh(args, payload=None, retries=4):
    """Run `gh` with optional JSON stdin; retry on secondary rate limits."""
    for attempt in range(retries):
        proc = subprocess.run(["gh", *args], input=json.dumps(payload) if payload else None,
                              capture_output=True, text=True)
        if proc.returncode == 0:
            return json.loads(proc.stdout) if proc.stdout.strip() else {}
        err = proc.stderr
        if "rate limit" in err.lower() or "abuse" in err.lower() or "502" in err:
            print(f"retry {attempt + 1}: {err.strip()[:160]}", flush=True)
            time.sleep(30 * (attempt + 1))
            continue
        if any(s in err for s in ("can't assign requested address", "timeout", "EOF", "connection reset")):
            print(f"network retry {attempt + 1}: {err.strip()[:120]}", flush=True)
            time.sleep(10 * (attempt + 1))  # transient socket errors: short backoff
            continue
        raise RuntimeError(f"gh {' '.join(args[:3])} failed: {err.strip()}")
    raise RuntimeError("gh: retries exhausted")


def rest(method, path, payload=None):
    args = ["api", "-X", method, path, "-H", "Accept: application/vnd.github+json"]
    if payload is not None:
        args += ["--input", "-"]
    return gh(args, payload)


def graphql(query, **variables):
    payload = {"query": query, "variables": variables}
    data = gh(["api", "graphql", "--input", "-"], payload)
    if data.get("errors"):
        raise RuntimeError(json.dumps(data["errors"], ensure_ascii=False))
    return data["data"]


def iter_tasks(scored):
    """Yield (epic, story, task) for every leaf task."""
    for epic in scored["epics"]:
        for story in epic["stories"]:
            for task in story["tasks"]:
                yield epic, story, task
