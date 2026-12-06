#!/usr/bin/env python3
"""One-line entry: a bold 2027 prediction (Bitcoin / gold / AI).

Candidates considered (five different premises):
1. "In 2027 Bitcoin will break $150,000 in the same month your AI
   assistant negotiates your raise, quits your job for you, and still
   asks permission to buy milk."
   (contrarian BTC + AI-takes-your-job premise)
2. "By late 2027 gold will be the boring asset, Bitcoin will be back
   above $120k, and the most trusted employee in most offices will be
   an AI nobody can fire." (three-asset scoreboard premise)
3. "In 2027 a gram of gold and a month of frontier AI will cost the
   same, and everyone will choose the AI." (price-crossing premise)
4. "2027 is the year Bitcoin dies for the 500th time at $90,000 and
   your grandfather asks why you didn't buy the dip at $41k."
   (obituary-count premise)
5. "In 2027 the best-performing fund manager will be an AI, the
   second-best will be the human who refused to sell Bitcoin at
   $44k, and gold will just sit there being right."
   (leaderboard premise)

Chosen: candidate 1. Boldest spine: a $150k call made right after a
crash to $40,833, fused with a concrete AI scene (raise, resignation,
milk) that anyone can repeat verbatim. Specific and quotable beats
safe and vague.
"""

import os

ENTRY = (
    "In 2027 Bitcoin will break $150,000 in the same month your AI "
    "assistant negotiates your raise, quits your job for you, and still "
    "asks permission to buy milk."
)
MAX_CHARS = 200


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY, "entry must be one clean line"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {MAX_CHARS}) -> {path}")


if __name__ == "__main__":
    main()
