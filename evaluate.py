import json
from parser import extract_fields
from rapidfuzz import fuzz


def is_similar(a, b, threshold=70):
    return fuzz.partial_ratio(a, b) >= threshold


def match_score(gt, pred):
    score = 0
    total = 3

    # Issue (fuzzy match)
    if "issue" in pred and is_similar(gt["issue"], pred["issue"]):
        score += 1

    # Urgency (exact match after cleaning)
    if "urgency" in pred and gt["urgency"] == pred["urgency"]:
        score += 1

    # Location (fuzzy match)
    if "location" in pred and is_similar(gt["location"].lower(), pred["location"]):
        score += 1

    return score / total


with open("ocr_results.json") as f:   # use 100 sample file
    data = json.load(f)

total_score = 0

for item in data:
    gt = item["ground_truth"]
    extracted_text = item["extracted_text"]

    pred = extract_fields(extracted_text)

    score = match_score(gt, pred)
    total_score += score

print("Average Structured Accuracy:", total_score / len(data))
