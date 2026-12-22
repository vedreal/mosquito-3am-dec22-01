"""The Mosquito That Found You at 3 A.M.: One Line.

Writes one funny line (<=100 chars) in the mosquito's voice, naming
the time, the place in the room, and the bite spot.
"""

LINE = (
    "3:12, I moved into your left slipper by the bed "
    "and bit your big toe: rent was due."
)


def main() -> None:
    import os

    # Gate guard: one line, 1-100 chars, all three required elements.
    assert "\n" not in LINE and 1 <= len(LINE) <= 100, len(LINE)
    assert "3:12" in LINE  # time
    assert "left slipper by the bed" in LINE  # place in the room
    assert "big toe" in LINE  # bite spot

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
