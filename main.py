"""One-Star Earth: An Alien's Verdict.

Writes the entry text -- a one-star review of planet Earth as filed by a
disappointed alien tourist -- to /output/entry.txt.

Pure standard library. Deterministic: the same text on every run.
"""

import os

REVIEW = (
    "I crossed four light-years for a two-week stay, and my luggage was "
    "inspected, weighed, charged, lost, found, and returned two days after "
    "I left. One star; the bag saw more of Earth than I did."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 250 characters and at
# most two sentences. Fail loudly instead of writing an invalid entry.
assert 1 <= len(REVIEW) <= 250, "review out of gate range: %d chars" % len(REVIEW)
assert REVIEW.count(".") + REVIEW.count("!") + REVIEW.count("?") <= 2, (
    "review exceeds two sentences"
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
