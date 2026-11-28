"""Extract only explicitly labelled resume evidence."""
import re

def extract_skills(fields):
    items = fields.get("skills", "").split(",")
    return {item.strip().casefold() for item in items if item.strip()}

def extract_background(fields):
    raw = fields.get("experience", "")
    match = re.fullmatch(r"(\d+)\s+months?", raw, re.I)
    return {
        "months": int(match[1]) if match else None,
        "education": fields.get("education", "unknown"),
    }

def run(state):
    profiles = {}
    for cid, resume in state["resumes"].items():
        fields = {}
        for line in resume.splitlines():
            key, sep, value = line.partition(":")
            if sep:
                fields[key.strip().lower()] = value.strip()
        profiles[cid] = {
            "skills": extract_skills(fields),
            **extract_background(fields),
        }
    state["profiles"] = profiles
    return f"{len(profiles)} profiles extracted"
