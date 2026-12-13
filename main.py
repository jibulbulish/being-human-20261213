# SPDX-License-Identifier: MIT
"""One-line product review of being human, for make.fun.

Writes the review to /output/entry.txt when that directory exists
(the grader's sandbox), otherwise to ./entry.txt for local runs.
Gate: UTF-8 text of 1 to 180 characters, not only white space.
Judge brief: a single sentence of 25 words or fewer that closes
with a star rating.
"""

import os

REVIEW = (
    "Five stars for the graphics, minus two because every sneeze "
    "uninstalls my soul and reinstalls it crooked: ★★★☆☆"
)


def main() -> None:
    text = REVIEW.strip()
    # Gate checks, exactly as the sealed scorer states them.
    assert 1 <= len(text) <= 180, f"gate: {len(text)} chars, need 1..180"
    assert text.strip(), "gate: text is only white space"
    text.encode("utf-8")  # gate: must be valid UTF-8
    # Judge-brief checks: one sentence, <= 25 words, ends in stars.
    assert len(text.split()) <= 25, "brief: more than 25 words"
    assert text.endswith("☆") or text.endswith("★"), "brief: no closing rating"
    assert text.count(".") == 0, "brief: not a single sentence"

    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {path}: {len(text)} chars, {len(text.split())} words")


if __name__ == "__main__":
    main()
