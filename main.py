"""Write the BTC price-call forecast to /output/entry.txt."""

import os

TEXT = (
    "BTC/USD $45,992 at 21:00 WIB, 5 Dec 2026. After $3.62B liquidations "
    "flushed price 52,449\u219242,000, the 44,000 reclaim holds; a 38.2% "
    "retrace of that 10,449 leg is 42,000+3,992=45,992, capped by thin "
    "weekend flow and 52,000 overhead. Lose 44,000 and 42,000 retests."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)
    assert 1 <= len(TEXT) <= 280


if __name__ == "__main__":
    main()
