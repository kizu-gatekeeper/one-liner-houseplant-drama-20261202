"""Write a neglected houseplant's most dramatic one-line complaint.

The plant speaks for itself, and three weeks without water has
turned it into a dying aristocrat: it has written its will in its
own fallen leaves, disinherited its owner in favour of the cactus
-- the one housemate built to survive this -- and outsourced the
ending to the sun. Betrayal, doom and wounded dignity in a single
line of 134 characters.
"""

import os

LINE = (
    "Three weeks, no water \u2014 I've written my will in fallen leaves, "
    "named the cactus my heir, and asked the sun to finish what you started."
)


def main() -> None:
    # The gate allows at most 140 characters; fail loudly in
    # development rather than ship a line that scores as invalid.
    assert len(LINE) <= 140, f"line is {len(LINE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
