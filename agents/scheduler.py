"""Assign unique slots to shortlisted applicants in rank order."""
def list_free_slots(slots):
    return iter(sorted(set(slots)))

def assign_slot(free):
    return next(free, "pending")

def run(state):
    free = list_free_slots(state["slots"])
    state["appointments"] = {
        cid: assign_slot(free) for cid in state["shortlist"]
    }
    return " | ".join(f"{cid} {slot}"
                      for cid, slot in state["appointments"].items())
