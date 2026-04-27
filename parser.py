import re
from rapidfuzz import fuzz

# Controlled vocab
ISSUES = [
    "water shortage",
    "food shortage",
    "medical emergency",
    "flood damage",
    "electricity issue"
]

URGENCY = ["low", "medium", "high"]


def clean_text(text):
    text = text.lower()

    corrections = {
        "iow": "low",
        "l0w": "low",
        "medixim": "medium",
        "miedium": "medium",
        "mediun": "medium",
        "hign": "high",
        "nigh": "high",
        "waler": "water",
        "waier": "water",
        "shorage": "shortage",
        "shorlage": "shortage",
        "eleciricity": "electricity",
        "eleclricity": "electricity",
        "medlcal": "medical",
        "merical": "medical",
        "locaiion": "location",
        "localion": "location"
    }

    for wrong, correct in corrections.items():
        text = text.replace(wrong, correct)

    return text


def best_match(text, choices):
    best = None
    best_score = 0

    for choice in choices:
        score = fuzz.partial_ratio(choice, text)
        if score > best_score:
            best_score = score
            best = choice

    return best if best_score > 60 else None


def extract_fields(text):
    text = clean_text(text)

    data = {}

    # 🔷 Location (more flexible regex)
    loc = re.search(r"(location|locat\w*)[:\s]+([a-z\s]+)", text)
    if loc:
        data["location"] = loc.group(2).strip()

    # 🔷 Issue (fuzzy classification)
    issue = best_match(text, ISSUES)
    if issue:
        data["issue"] = issue

    # 🔷 Urgency (fuzzy classification)
    urgency = best_match(text, URGENCY)
    if urgency:
        data["urgency"] = urgency

    return data
