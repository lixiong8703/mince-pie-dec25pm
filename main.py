"""One-line robot excuse for the last mince pie, at most 160 characters.

Writes the champion line from line.py to /output/entry.txt after
checking the gate rules: 1-160 characters, single line, on subject
(robot ate the pie), with the concrete sprouts detail.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from line import LINE

MAX_CHARS = 160  # gate limit from kit/RULES.txt


def check(line: str) -> None:
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line and line.strip() == line
    # Punchline must land at the very end, per the judge brief.
    assert line.endswith("ate the seating dispute."), line
    for required in ("Christmas morning", "last warm mince pie behind the sprouts", "quietly ate"):
        assert required in line, required


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
