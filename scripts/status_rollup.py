"""Status rules derived from the Sun* guideline workflows (Dev Task / Story / Epic)."""

DONE = {"Closed"}
ACTIVE = {"In Progress", "In Review", "Technical Review Failed"}


def task_status(sprint, sim):
    """Sprint 1 statuses come from the simulation file; Sprint 2 is estimated & ready; later is New."""
    if sim.get("status"):
        return sim["status"]
    return "Investigated & Estimated" if sprint == 2 else "New"


def story_status(children):
    if all(c in DONE for c in children):
        return "QA Testing Passed"  # dev + test design done; UAT happens at milestone end
    if any(c in DONE or c in ACTIVE for c in children):
        return "In Progress"
    if any(c == "Investigated & Estimated" for c in children):
        return "Issued Dev Task"
    return "New"


def epic_status(stories):
    return "New" if all(s in {"New", "Issued Dev Task"} for s in stories) else "In Progress"
