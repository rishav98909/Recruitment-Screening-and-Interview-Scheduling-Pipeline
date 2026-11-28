"""Rank on documented points and explain every total."""
def rank_profiles(profiles):
    return sorted(profiles, key=lambda cid: (-profiles[cid]["score"], cid))

def explain_score(profile):
    return ", ".join(f"{key} {note} (+{points})"
                     for key, (points, note) in profile["evidence"].items())

def run(state):
    profiles = state["profiles"]
    state["ranked"] = rank_profiles(profiles)
    for cid in state["ranked"]:
        profiles[cid]["reason"] = explain_score(profiles[cid])
    state["shortlist"] = state["ranked"][:state["job"]["places"]]
    return "shortlisted " + ", ".join(state["shortlist"])
