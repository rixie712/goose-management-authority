import os

# The excuse has to be sayable out loud at the office door.
# One goose, one blocked route, and a whole management
# structure nobody dared argue with.
LINE = "I'm late because a goose promoted itself to management, revoked my parking spot, and is now reviewing my attitude."

# One line only: squeeze out any double spaces from edits.
LINE = " ".join(LINE.split())

assert LINE, "entry must not be empty"
assert "\n" not in LINE, "one line only"
assert len(LINE) <= 200, len(LINE)

assert LINE.endswith("."), "excuse ends with a full stop"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE.rstrip() + "\n")
