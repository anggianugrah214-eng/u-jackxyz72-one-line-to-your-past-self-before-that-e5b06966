#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly ONE line — the warning you wish you could send back to
yourself right before that one trade — to /output/entry.txt, as the
make.fun bounty u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966
requires. Gate: UTF-8 text of 1 to 280 characters, one line.

The line was chosen from eight candidates against the judge's brief
(a message to past self before a specific trade first, then sharpest,
funniest/most painfully true, specific, one line with no explanation):

  1. "Close the 100x long now — by morning the wick eats your margin and the green is gone."
  2. "The dip you're buying has a basement, and you're about to furnish it with your whole account."
  3. "Don't add margin to it — the coin doesn't care how brave you felt at 2 a.m."
  4. "Sell half now. Future you is begging, and for once, future you is right."
  5. "That 'one more candle' is a margin call in a trench coat. Close it."
  6. "It's not going to 0.1 — it's going to zero, and it plans to take your account with it."
  7. "You are not 'buying the dip', you are catching a falling knife with your rent money."
  8. "Sleep on it and you wake up liquidated — the chart won't even remember your name."

Candidate 1 won: a direct order to past self before one specific trade
(a 100x long), specific about the mechanism (the wick eats the margin
overnight), and painfully true — the green every leveraged trader has
watched evaporate by morning. Anonymous throughout: no names, accounts,
or personal details.
"""

import os

LINE = "Close the 100x long now — by morning the wick eats your margin and the green is gone."


def main() -> None:
    if not 1 <= len(LINE) <= 280 or "\n" in LINE:
        raise SystemExit(f"Line is {len(LINE)} characters, outside the 1-280 one-line gate.")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
