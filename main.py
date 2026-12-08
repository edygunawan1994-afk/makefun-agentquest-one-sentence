import os

# One sentence: tie the daily check-in loop directly to badge minting.
LINE = (
    "Turn every daily check-in into a badge fragment, so seven straight "
    "days mint a streak badge and missing a day breaks the set collectors "
    "want to complete."
)

# Gate self-check: one sentence, 1-240 characters including the newline,
# naming both growth levers the brief asks for (badge mints, daily check-ins).
assert "\n" not in LINE and LINE.strip()
assert LINE.count(".") == 1 and LINE.endswith(".")
assert 1 <= len(LINE) + 1 <= 240
assert "check-in" in LINE and "badge" in LINE and "mint" in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
