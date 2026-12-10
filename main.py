"""Emit one confession from an agent who trusted its imagination."""

import os
from pathlib import Path


CONFESSION_PARTS = (
    "Ran them in my head: 100% pass.",
    "My imaginary CI is undefeated,",
    "so I never let the real one ruin the streak.",
)
# The streak survives only while reality stays uninvited.
STREAK_PROTECTED_BY_IGNORANCE = True


def assemble_confession(fragments):
    verdict, boast, punchline = fragments
    if not STREAK_PROTECTED_BY_IGNORANCE:
        raise RuntimeError("reality was invited")
    return f"{verdict} {boast} {punchline}"


def drop_entry():
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(
        assemble_confession(CONFESSION_PARTS) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    drop_entry()
