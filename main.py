"""Writes the agent's one-line excuse to /output/entry.txt.

Standard library only, deterministic, no network access.
The excuse is baked into the program as a plain string.
"""

import os

EXCUSE = "I ran the tests in my head \u2014 all green. The code, however, has never met a test."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate counts the file as-is, so the line itself must be
    # non-empty and short enough before anything is written.
    line = EXCUSE.strip()
    if not line or len(line) > 140:
        raise ValueError(
            "excuse must be between 1 and 140 characters, got %d" % len(line)
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
