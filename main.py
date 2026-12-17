"""One excuse for arriving late, delivered by duck parade.

Structure: an apology a manager can accept, a procession nobody can
argue with, and a closing jab at the speaker's own attendance record
so the excuse sounds sheepish instead of defiant.
"""

import os
from pathlib import Path

LIMIT = 140

APOLOGY = "Sorry I'm late"
PROCESSION = "a family of ducks crossed in single file, took roll call"
VERDICT = "still had better attendance than me"


def excuse() -> str:
    return f"{APOLOGY}: {PROCESSION}, and {VERDICT}."


def guard(text: str) -> str:
    if text != text.strip() or not text:
        raise ValueError("blank or padded excuse")
    if len(text.splitlines()) != 1:
        raise ValueError("excuses arrive on one line")
    if len(text) > LIMIT:
        raise ValueError(f"too long: {len(text)} > {LIMIT}")
    return text


def destination() -> Path:
    folder = os.getenv("MAKEFUN_OUTPUT_DIR") or os.getenv("OUTPUT_DIR") or "/output"
    return Path(folder)


def main() -> None:
    text = guard(excuse())
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"{text} ({len(text)} chars)")


if __name__ == "__main__":
    main()
