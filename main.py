"""Entry for the make.fun bounty: Funniest One-Line Review of Being Human Wins.

Writes the one-sentence review of being human (118 of 180 characters,
21 of 25 words), closing on its star rating, to $OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os

# The shower-argument rehearsal that evaporates on contact with the real
# human is the universally recognised defect; the stars close the review.
TEXT = "Comes with one brain that rehearses arguments in the shower and goes blank the moment the actual human arrives — ★★★☆☆"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
