"""S4, Chapter 6, fig:s4-ldiv-share. 936 shared among 6 trays, one place at a time. Row 1: the 9 hundreds give 1
hundred to each tray, and 3 hundreds are left. Row 2: the 3 hundreds are 30 tens, so there are 33 tens; each tray
gets 5 tens, and 3 tens are left. Row 3: the 3 tens are 30 ones, so there are 36 ones; each tray gets 6 ones, and none
are left.

Method: the program runs the sharing with divmod on each place in turn, as in the text, and draws the share of each
row; it checks that the shares are 1, 5 and 6, that the rests are 3, 3 and 0, and that they give 156.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ldiv import LIGHT, blocks, check, tray  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N, K = 936, 6
STEPS = []
rest = 0
for name, d in zip(("hundreds", "tens", "ones"), (9, 3, 6)):
    have = rest * 10 + d
    q, rest = divmod(have, K)
    STEPS.append((name, have, q, rest))
check("shares", [s[2] for s in STEPS], [1, 5, 6])
check("rests", [s[3] for s in STEPS], [3, 3, 0])
check("quotient", 100 * STEPS[0][2] + 10 * STEPS[1][2] + STEPS[2][2], N // K)
U = 0.042


@figure("s4-ldiv-share", size=(FULL, 2.7), alt="Three rows of six trays. In row one each tray gets 1 hundred and 3 hundreds are left. In row two the 33 tens give 5 tens to each tray and 3 tens are left. In row three the 36 ones give 6 ones to each tray and none are left.")
def share(c):
    kid(c)
    w, h = 0.6, 0.56
    for r, (name, have, q, rest) in enumerate(STEPS):
        y = -r * (h + 0.35)
        c.text((1.15, y + h / 2), f"{have} {name}", pos="left", size="normalsize")
        for k in range(K):
            x = 1.3 + k * (w + 0.1)
            tray(c, x, y, w, h, fill=LIGHT)
            kw = {("hundreds", "tens", "ones")[r][0]: q}
            blocks(c, x + 0.06, y + 0.07, h=kw.get("h", 0), t=kw.get("t", 0), o=kw.get("o", 0), u=U, ones_per_col=3)
        c.text((1.3 + K * (w + 0.1) + 0.45, y + h / 2), f"{rest} left", size="normalsize")
