#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices (Variant A).

Writes a single line — the review a cat would write about its human's
life choices, in the cat's own voice — to /output/entry.txt.
Deterministic: the same line every run, no randomness, no network,
no reading files outside the repo.
"""

import os

LINE = (
    "Eleven hours at the laptop, one scratch behind the ear, and the bowl "
    "is empty again. He calls it a career. I call it theft."
)


def main() -> None:
    # Self-check the gate: 1-199 chars, single line, not whitespace only.
    assert 1 <= len(LINE) <= 199 and LINE.strip() and "\n" not in LINE, (
        "entry line violates the 1-199 char gate: %r" % LINE
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Mirror to the repo root; the read-only grader sandbox must not
    # crash the run if this fails, so guard it.
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
