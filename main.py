"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message (<=180 chars, <=25 words)
for an everyday human problem, with a realistic error code attached.
"""

import os

LINE = (
    "Error 404: Sock not found \u2014 the dryer claims it never existed, "
    "please check the void behind the washing machine."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, must be 1-180"
    assert LINE.strip(), "line must not be only whitespace"
    assert len(LINE.split()) <= 25, f"{len(LINE.split())} words, max 25"
    assert LINE.count(".") == 1 and LINE.rstrip().endswith("."), (
        "entry must be exactly one sentence"
    )
    assert LINE.startswith("Error 404"), "error code must lead the message"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
