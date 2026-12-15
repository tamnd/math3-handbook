"""S4, Chapter 4, fig:s4-tens4-game. The game "Zero cards": each player chooses two of three digit cards, puts
the zero cards 0 and 00 behind them, and multiplies, to come as near to 10 000 as they can. (a) Ben chose 3 and 4:
30 x 400 = 12 000, which is 2000 away; (b) Kim chose 2 and 5: 20 x 500 = 10 000, right on the target.

Method: the code tries every way to put the zero cards on the digit cards and checks that the product does not
change: 30 x 400 = 300 x 40 = 12 000 and 20 x 500 = 200 x 50 = 10 000.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_tens4 import FILL, LIGHT, THIN, tex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

HANDS = [("Ben", 3, 4), ("Kim", 2, 5)]
for _, p, q in HANDS:
    assert len({(p * 10) * (q * 100), (p * 100) * (q * 10)}) == 1
assert 30 * 400 == 12_000 and 20 * 500 == 10_000
CW, CH = 0.5, 0.7


def card(c, x, y, text, zero=False):
    c.rounded_rect(x, y, x + CW * (1.3 if len(text) > 1 else 1), y + CH, 0.06, color="ink", width=THIN,
                   fill=LIGHT if zero else FILL)
    c.label((x + CW * (1.3 if len(text) > 1 else 1) / 2, y + CH / 2), text, pos="center", size="large")
    return x + CW * (1.3 if len(text) > 1 else 1) + 0.12


@figure("s4-tens4-game", size=(FULL, 1.6), panels=2, ratios=(1, 1), share=True, alt="Two rows of cards. Ben puts down the cards 3, 0, 4 and 00 and makes 30 times 400, which is 12 000. Kim puts down the cards 2, 0, 5 and 00 and makes 20 times 500, which is 10 000.")
def game(a, b):
    for c, (name, p, q) in ((a, HANDS[0]), (b, HANDS[1])):
        kid(c)
        x = 0.0
        for t, z in ((str(p), False), ("0", True), (str(q), False), ("00", True)):
            x = card(c, x, 0.0, t, z)
        c.label((x / 2, -0.15), f"{p * 10} \\times {q * 100} = {tex(p * q * 1000)}", pos="below", size="large")
        c.caption = name
