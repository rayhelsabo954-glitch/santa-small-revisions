#!/usr/bin/env python3
"""Santa explains the late delivery at the door.

The joke turns the cookies-and-milk ritual into office paperwork:
beside the expected snack sat a 400-page list of "small revisions",
and the elves, being thorough, made Santa initial every page before
he could leave. The excuse is one line, spoken by Santa himself,
with the punchline saved for the final words.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late\u2014beside the cookies and milk was a 400-page "
    "list of 'small revisions,' and the elves made me initial every page."
)


def check_excuse(text):
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"excuse is {len(text)} chars, expected 1-200")
    if not text.endswith("."):
        raise ValueError("excuse must end as one complete sentence")
    return text


def main():
    excuse = check_excuse(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(excuse, encoding="utf-8")
    target.chmod(0o644)
    print(excuse)


if __name__ == "__main__":
    main()
