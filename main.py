"""One tiny invented holiday, written to /output/entry.txt."""

import os

LINE = (
    "Leftovers' Big Night: serve yesterday's leftovers on the good "
    "plate tonight, light a candle, and call it the tasting menu."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(LINE) <= 140
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
