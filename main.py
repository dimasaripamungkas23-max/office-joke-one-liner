#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun entry.

Writes a single original office-life joke (one sentence, 104 characters) to
/output/entry.txt. The joke: an employee asks for a quiet room to focus and
is rewarded with a calendar invite titled "Focus Time" — with fourteen
attendees. The contradiction is the punchline: a meeting about focus that
destroys focus. The gate allows 1–199 characters, so the program also
enforces exactly one sentence.
"""

import os

SENTENCE = (
    "I asked for a quiet room to focus and got a calendar invite titled "
    "'Focus Time' with fourteen attendees."
)


def main() -> None:
    if not 1 <= len(SENTENCE) <= 199:
        raise SystemExit(f"sentence must be 1-199 chars, got {len(SENTENCE)}")
    if SENTENCE.strip() != SENTENCE or not SENTENCE.strip():
        raise SystemExit("sentence must not be only whitespace")
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise SystemExit("sentence must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
