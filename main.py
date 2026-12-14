"""The excuse is a duck, a train, and photographic evidence."""

from pathlib import Path

CAUSE = "My train stopped for a duck on the tracks"
OUTCOME = "the driver negotiated, the duck won, and I have the photos."


def excuse() -> str:
    # Negotiation failed, evidence retained: an airtight excuse.
    return f"{CAUSE}; {OUTCOME}"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(excuse(), encoding="utf-8")


if __name__ == "__main__":
    main()
