"""S4, Chapter 6, fig:s4-ldiv-tries. Three tries for the first digit of 936 / 12, that is, for 93 tens shared by
12. Try 9: 9 x 12 = 108 is more than 93, too big. Try 8: 96 is more than 93, too big. Try 7: 84, and 93 - 84 = 9 is
less than 12, so 7 fits.

Method: for each try the program computes k x 12 and the rest, and checks that only 7 gives a rest from 0 to 11.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ldiv import LIGHT, MID, check  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

TRIES = [(k, 12 * k, 93 - 12 * k) for k in (9, 8, 7)]
FITS = [0 <= r < 12 for _, _, r in TRIES]
check("fits", FITS, [False, False, True])


@figure("s4-ldiv-tries", size=(FULL, 1.3), alt="Three cards. Try 9: 9 times 12 is 108, too big. Try 8: 8 times 12 is 96, too big. Try 7: 7 times 12 is 84, and 93 minus 84 is 9, which fits.")
def tries(c):
    kid(c)
    w, h = 1.6, 0.95
    for i, ((k, p, r), ok) in enumerate(zip(TRIES, FITS)):
        x = i * (w + 0.25)
        c.rounded_rect(x, 0, x + w, h, 0.1, color="ink", width=0.7, fill=MID if ok else LIGHT)
        c.label((x + w / 2, h - 0.25), f"{k} \\times 12 = {p}", pos="center", size="normalsize")
        if ok:
            c.label((x + w / 2, 0.27), f"93 - {p} = {r}", pos="center", size="normalsize")
        else:
            c.text((x + w / 2, 0.27), "more than 93", size="normalsize")
