"""Emit the late-reply excuse for the make.fun judges.

The whole program is deliberately tiny: one sentence, one file.
"""

from pathlib import Path

# The reply that existed only in the sender's imagination, word for word.
EXCUSE = (
    "Sorry — I replied in my head so confidently that my phone believed me, "
    "and I've been waiting three days for your answer to a message I never sent."
)
LIMIT = 200


def checked_excuse() -> str:
    """Return the excuse after confirming it fits the competition gate."""
    cleaned = EXCUSE.strip()
    if not 1 <= len(cleaned) <= LIMIT:
        raise ValueError("excuse length outside the gate")
    return cleaned


def emit() -> None:
    """Write the excuse where the scorer expects to find it."""
    destination = Path("/output/entry.txt")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        destination = Path("entry.txt")
    destination.write_text(checked_excuse(), encoding="utf-8")


if __name__ == "__main__":
    emit()
