"""Flag unexpected scoring fields and sensitive rationale terms."""
import re

ALLOWED = {"SQL", "Excel", "experience"}
SENSITIVE = r"\b(age|gender|religion|caste|race|marital status)\b"

def check_fields(evidence):
    return sorted(set(evidence) - ALLOWED)

def check_reason(reason):
    return re.findall(SENSITIVE, reason, re.I)

def run(state):
    flags = {}
    for cid, profile in state["profiles"].items():
        hits = check_fields(profile["evidence"])
        hits += check_reason(profile["reason"])
        if hits:
            flags[cid] = hits
    state["review_flags"] = flags
    return "held for review" if flags else "review passed"
