"""LateMate: write a boss-ready late excuse entry for make.fun."""

import os
from pathlib import Path

ENTRY = (
    "LateMate writes boss-ready late excuses in 10 seconds: pick a tone, "
    "copy, send. 'My lift stopped at all 14 floors to collect Monday.' "
    "Download free."
)


def validate(text: str) -> str:
    """Return the entry after checking it is one line of 1-160 chars."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    return text


def main() -> None:
    text = validate(ENTRY)
    out_dir = Path(os.environ.get("ENTRY_OUT", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
