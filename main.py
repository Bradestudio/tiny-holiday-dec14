"""Name a tiny holiday for today: one funny line, stdlib only, no network."""

import os

HOLIDAY = (
    "National Blanket-Cape Day: Declare The Couch A Tiny Kingdom "
    "And Tax Every Snack Exactly One Bite"
)


def write_entry(line):
    """Write the line to /output/entry.txt, falling back to output/entry.txt."""
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or output/")


def main():
    holiday = " ".join(HOLIDAY.split())
    assert "\n" not in holiday
    assert len(holiday.split()) <= 25
    line = holiday + "\n"
    write_entry(line)
    print(holiday)


if __name__ == "__main__":
    main()
