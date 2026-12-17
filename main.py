"""A reusable cold-email subject formula shown with a completed example, under 280 characters and fewer than 40 words."""

import os

ENTRY = "Formula: [Their pain] + [specific result] in [timeframe]? | Example: Losing trial signups? We cut onboarding drop-off 31% in 14 days — want the teardown?"

assert 1 <= len(ENTRY) <= 280, len(ENTRY)
assert len(ENTRY.split()) < 40, len(ENTRY.split())
assert len(ENTRY.split()) <= 30, "keep a safety margin under the 40-word gate"
assert ENTRY == ENTRY.strip(), "no leading/trailing whitespace"
assert "\n" not in ENTRY and "\r" not in ENTRY
assert ENTRY.startswith("Formula: ") and " | Example: " in ENTRY
assert ENTRY.count("?") >= 2, "formula and example should both ask a question"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")
