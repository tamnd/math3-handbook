"""S4, Chapter 1, fig:s4-mil-counter. One more than 9999: a counter shows 9999; add 1, and each 9 turns to 0 and
passes 1 to the place on its left, so the counter shows 10 000, a five-digit number.

Method: the code adds 1 to 9999 digit by digit from the right, as the counter does, and checks that it carries at
each of the four places and that the result is 10 000.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import LIGHT, LINE, hop  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

START = 9999


def add_one(n, places=5):
    d = [int(x) for x in str(n).rjust(places, "0")]
    carries = 0
    i = places - 1
    d[i] += 1
    while d[i] == 10:
        d[i] = 0
        d[i - 1] += 1
        carries += 1
        i -= 1
    return d, carries


AFTER, CARRIES = add_one(START)
assert CARRIES == 4 and int("".join(map(str, AFTER))) == START + 1 == 10000
CW = 0.7


def wheels(c, digits, y, show_lead):
    for i, d in enumerate(digits):
        x = i * (CW + 0.1)
        c.polygon([(x, y), (x + CW, y), (x + CW, y + 0.9), (x, y + 0.9)], color="ink", width=LINE,
                  fill=LIGHT if (i or show_lead) else "white")
        if i or show_lead:
            c.label((x + CW / 2, y + 0.45), str(d), pos="center", size="Large")


@figure("s4-mil-counter", size=(FULL * 0.75, 2.4), alt="A counter shows 9999. After one more, each 9 turns to 0 and passes 1 to the left, and the counter shows 10 000.")
def counter(c):
    kid(c)
    wheels(c, [0, 9, 9, 9, 9], 1.6, False)
    wheels(c, AFTER, 0.0, True)
    c.arrow((4 * (CW + 0.1) + CW + 0.4, 2.05), (4 * (CW + 0.1) + CW + 0.4, 0.45), color="accent")
    c.text((4 * (CW + 0.1) + CW + 0.65, 1.25), "$+1$", pos="right", size="large", color="accent")
    for i in range(4, 0, -1):
        x = i * (CW + 0.1) + CW / 2
        hop(c, x, x - (CW + 0.1), y=2.6, label="1", height=0.3, size="small")
    c.text((-0.25, 2.05), "9999", pos="left", size="normalsize")
    c.text((-0.25, 0.45), "$10\\,000$", pos="left", size="normalsize")
