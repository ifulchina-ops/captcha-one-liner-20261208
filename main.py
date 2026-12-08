"""Funniest CAPTCHA One-Liner.

Writes one line a CAPTCHA challenge says to a human proving they are
not a robot, to /output/entry.txt for the make.fun judge. Gate:
UTF-8 text, 1-200 characters, not only white space.

Judge criteria, most important first: (1) the machine speaking to
that human, (2) the joke lands on the first read with a real twist
or sting, (3) polite, suspicious, faintly smug - a voice only a
CAPTCHA could have, (4) tight within 200 characters, (5) a fresh
angle, not a robot joke everyone has already read.

Drafts considered:
  1. Select all squares with traffic lights. Take your time - I've
     already decided you're a robot; this is just the paperwork.
  2. Please prove you're human by identifying every bus. Incorrect.
     The bus was in the corner you emotionally skipped.
  3. Congratulations, you clicked the bicycle. Now explain why a
     human would need three attempts and a prayer.
  4. I'm not saying you're a robot. I'm saying the traffic light
     has filed a restraining order.
  5. Select all images with crosswalks. If you miss the one under
     the truck, so be it - mortality is very human of you.
  6. Prove you're human: click every hydrant. Yes, even the blurry
     one. Especially the blurry one. I enjoy this.
  7. Verification failed. Please try again, slower this time, like
     someone who has ever waited for a bus in the rain.
  8. Select all squares with traffic lights. The pole counts. The
     pole has always counted. We just wanted to watch you doubt.
  9. I'm a simple checkbox. You're the one sweating over nine
     blurry buses. Who's the machine here, exactly?
 10. Please wait while we verify you're human. The other robots
     are also waiting. They brought snacks.

Pairwise self-judging: draft 4 loses on criterion 1 (no challenge
being issued). Draft 7 is pretty but slow on criterion 2. Draft 9's
reversal is a robot joke many have read (criterion 5). Draft 6 has
the smug power trip but a generic hydrant. Draft 3 stings well.
Draft 1 (paperwork) and draft 8 (the pole) reach the final: both
are pure CAPTCHA voice with a first-read twist.
"""

import os

# Final pick after the head-to-head: draft 8, tightened. Draft 1's
# rigged verdict ("already decided you're a robot") is a shape many
# robot jokes share, so it loses on freshness. The pole is the most
# CAPTCHA-specific pain there is - every human has stared at that
# sliver of pole wondering if it counts - and "I just enjoy watching
# you doubt yourself" is the machine's tiny power trip in one sting:
# polite "please", smug "yes", then the confession. Draft 1 stays
# as the tested backup (121 characters) if a duplicate ever forces
# a swap.
LINE = (
    "Please select all squares with traffic lights. Yes, the pole "
    "counts. It always counted. I just enjoy watching you doubt "
    "yourself."
)


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
