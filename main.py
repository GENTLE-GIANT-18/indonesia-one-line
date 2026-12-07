# indonesia-one-line: deliver the one-line portrait of Indonesia, exactly as stored.
#
# The line is a single stored sentence promoting Indonesia: seventeen
# thousand islands, volcano sunrises in Bali, rendang that ruins every
# other beef dish, and strangers who treat you like family before you
# have finished saying hello. Nothing in this file invents the line.
# It reads the stored line, checks it is a real one-liner inside the
# 1-to-280-character gate, and drops it at /output/entry.txt where the
# scorer looks. A blank or over-long line is refused rather than shipped.

from pathlib import Path
from sys import stderr

PORTRAIT_FILE = "entry.txt"
DEST = Path("/output/entry.txt")
MIN_LEN = 1
MAX_LEN = 280


def fetch_portrait() -> str:
    """Pull the stored Indonesia portrait from beside this file."""
    beside = Path(__file__).resolve().with_name(PORTRAIT_FILE)
    return beside.read_text(encoding="utf-8")


def portrait_fits(portrait: str) -> bool:
    """True when the portrait is one non-blank line inside the gate."""
    stripped = portrait.strip()
    return bool(stripped) and MIN_LEN <= len(portrait) <= MAX_LEN


def send_portrait(portrait: str) -> int:
    """Drop the portrait at the scored path and say how long it is."""
    if not portrait_fits(portrait):
        print("portrait fails the 1-to-280-character gate", file=stderr)
        return 1
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(portrait, encoding="utf-8")
    print(f"portrait delivered: {len(portrait)} characters at {DEST}")
    return 0


def main() -> int:
    """Read the stored Indonesia portrait and deliver it for scoring."""
    return send_portrait(fetch_portrait())


if __name__ == "__main__":
    raise SystemExit(main())
