#!/usr/bin/env python3
"""One-line entry: The Apology After the Wrong Fix.

Writes the apology line to /output/entry.txt. Pure Python standard
library only: no third-party packages, no network, deterministic.

The line is not stored as one literal. It is assembled from named
clauses, each holding one beat of the apology, and a small composer
joins them in reading order into the single entry line.
"""

import os

# Named clauses of the apology, in reading order. Each clause is one
# beat: the apology itself, the pause, the confident claim, the turn,
# and the punchline that undercuts the claim.
CLAUSES = {
    "opening": "Sorry",
    "pause": "\u2014",
    "claim": "I fixed the bug so confidently",
    "turn": "that I didn't notice",
    "punchline": "the bug I fixed wasn't the bug.",
}

# The order the clauses are read aloud in.
ORDER = ("opening", "pause", "claim", "turn", "punchline")


def compose(clauses, order):
    """Join the named clauses into the single entry line."""
    parts = [clauses[name] for name in order]
    return " ".join(parts)


def entry_line():
    """Return the finished apology line."""
    return compose(CLAUSES, ORDER)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry_line() + "\n")


if __name__ == "__main__":
    main()
