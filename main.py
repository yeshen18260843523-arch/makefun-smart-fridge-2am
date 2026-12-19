#!/usr/bin/env python3
"""What the smart fridge is really judging at 2 a.m."""
from pathlib import Path

FRIDGE_VERDICT = (
    "At 2 a.m. my smart fridge doesn't judge the cheese \u2014 it judges that "
    "I called it 'meal prep' while eating it over the sink in the dark."
)
LIMIT = 160

def validate_verdict(line):
    if len(line) > LIMIT:
        raise ValueError(f"verdict runs {len(line)} chars, limit is {LIMIT}")
    if line.count("\n") or line.count("\r"):
        raise ValueError("verdict must stay on a single line")
    if "\t" in line or any(ord(c) < 32 for c in line):
        raise ValueError("tabs and control characters are not welcome")
    if "fridge" not in line:
        raise ValueError("the fridge must appear in its own verdict")
    if "2 a.m." not in line:
        raise ValueError("judgement only happens at 2 a.m.")
    if "  " in line:
        raise ValueError("double spaces look guilty")

def emit(line):
    validate_verdict(line)
    dest = Path("/output/entry.txt") if Path("/output").exists() else Path.cwd() / "entry.txt"
    dest.write_text(line, encoding="utf-8")
    print(line)
    print(len(line))

if __name__ == "__main__":
    emit(FRIDGE_VERDICT)
