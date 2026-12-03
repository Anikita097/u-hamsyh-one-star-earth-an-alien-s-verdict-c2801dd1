"""One-Star Earth: An Alien's Verdict — make.fun entry.

A one-star review of planet Earth filed by a disappointed alien
tourist, in no more than two sentences: the brochure promised a blue
paradise, but the locals charge rent for a planet they didn't build
and queue for hours to stare at glowing rectangles. The program
writes that review, and nothing else, to /output/entry.txt so the
house judge can read it. The entry is deterministic: every run writes
the exact same text, so the two grading runs agree byte for byte. It
must fit the gate: 1 to 250 UTF-8 characters, not only white space,
and at most two sentences.
"""

import os

# Revision 2: sharper alien voice — the air itself smells wrong, the
# glowing-rectangle queue stays, and the grievance lands as a fine on
# the spacecraft, not just a ticket.
LINE = (
    "One star. The brochure promised a blue paradise, but the air "
    "smells of traffic, the locals queue for hours to stare at glowing "
    "rectangles, and my spacecraft got a parking ticket - I came for a "
    "holiday and left with a fine."
)


def main() -> None:
    """Write the two-sentence review to /output/entry.txt (no trailing newline)."""
    # The gate only accepts 1 to 250 characters and the brief allows
    # at most two sentences: fail loudly here rather than shipping an
    # entry the judge never sees.
    assert 1 <= len(LINE) <= 250, (
        f"review is {len(LINE)} chars, gate needs 1-250"
    )
    assert LINE.count(".") <= 2 and LINE.rstrip().endswith("."), (
        "entry must be at most two sentences"
    )
    assert "\n" not in LINE, "entry must be a single block of text"
    assert LINE.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
