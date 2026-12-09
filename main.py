#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — one line of comedy about Wi-Fi passwords.

Writes the entry to /output/entry.txt.
Gate (from the competition kit): /output/entry.txt must be UTF-8 text of
1 to 140 characters, not only white space.

Three candidates, judged against the brief (on-topic first, then unexpected
turn, economy, repeatability):

A. "My Wi-Fi password is 'incorrect', so when I mistype it the router
   confirms: 'Your password is incorrect.'"
   Sharp logic paradox, very tight — but a well-circulated internet joke,
   and the reader has to parse the quotes to get it.

B. "The Wi-Fi password is 'Iloveyou' — which is awkward, because now every
   guest has to declare their love before they can check email."
   Fresh, visual turn: the password itself forces a love confession just to
   get online. Most tellable of the three.

   REVISION (second pass, tightened): "which is awkward, because" explains
   the joke instead of landing it, and "before they can" wastes four words.
   Cut both, switch to first person for a tellable voice:
   "Our Wi-Fi password is 'Iloveyou' — now every guest has to declare
   their love just to check email." Shorter, faster, same snap.

C. "My router's password is 'admin' — I changed it once, forgot the new
   one, and now the reset button and I have a standing weekly appointment."
   Relatable, but the turn is soft — a standing appointment is a smile,
   not a snap.

Pairwise: B beats A (fresher turn, more repeatable), B beats C (sharper
snap, password itself is the punchline), A beats C. Winner: B.
"""

import os

ENTRY = (
    "Our Wi-Fi password is 'Iloveyou' \u2014 now every guest has to declare "
    "their love just to check email."
)


def main():
    # Gate self-check: exactly one line, 1-140 characters, non-blank.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
