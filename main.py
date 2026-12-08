"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt: one sentence, plain words, something a person
beginning again can act on the same day.
"""

from pathlib import Path

LINE = (
    "Do the smallest useful thing you can finish in ten minutes, "
    "then let that one win carry you into tomorrow."
)


def main() -> None:
    # The gate allows 1 to 120 characters; the line is 106, one sentence.
    assert 1 <= len(LINE) <= 120, "line must fit the 1-120 character gate"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
