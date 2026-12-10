#!/usr/bin/env python3
"""Write one verifiable line about Bitcoin and AI agents in 2027."""

LINE = (
    "By 31 Dec 2027, Bitcoin closes between $120,000 and $200,000, "
    "and AI agents still initiate under 10% of daily on-chain transactions "
    "-- adoption lags the hype."
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text
    assert 0 < len(text) <= 200
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
