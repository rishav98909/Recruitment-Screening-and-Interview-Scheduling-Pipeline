"""Score only the requirements declared in the job."""
def compare_skills(profile, job):
    evidence = {}
    for skill, weight in job["skills"].items():
        found = skill.casefold() in profile["skills"]
        evidence[skill] = (weight if found else 0,
                           "listed" if found else "unlisted")
    return evidence

def score_experience(profile, job):
    months = profile["months"]
    passed = months is not None and months >= job["months"]
    note = "unknown" if months is None else f"{months} months"
    return (job["experience_points"] if passed else 0, note)

def run(state):
    job = state["job"]
    for profile in state["profiles"].values():
        evidence = compare_skills(profile, job)
        evidence["experience"] = score_experience(profile, job)
        profile["evidence"] = evidence
        profile["score"] = sum(p for p, note in evidence.values())
    return "scores and evidence recorded"
