"""Wallet Horoscopes for Next Week — one-line entry writer."""

import os

ENTRY = (
    "Moon in liquidation: a stranger's shitcoin flirts, "
    "your stop-loss ghosts, your wallet calls the bag research."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)

    print(ENTRY)
    print(f"wrote {out_path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
