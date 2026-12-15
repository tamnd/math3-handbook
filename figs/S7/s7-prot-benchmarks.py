"""S7, Chapter 2, fig:prot-benchmarks. Angles to remember for a guess: 30, 45, 60, 90, 120 and 150 degrees, each
with one arm to the right. The right angle has its square mark; 45 is half of it, 135 and 150 are more than it.

Method: each angle has the arms at 0 and at d; the six values are the multiples of 15 and 30 that the text names,
and an assert checks their order.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import arm, deg, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

DS = [30, 45, 60, 90, 120, 150]
assert DS == sorted(DS) and all(d % 15 == 0 for d in DS)
L = 1.5
XS = [0.0, 2.1, 4.2, 6.2, 8.4, 10.9]


@figure("s7-prot-benchmarks", size=(FULL, 1.3), alt="Six angles with one arm to the right: 30, 45, 60, 90, 120 and 150 degrees.")
def prot_benchmarks(c):
    kid(c)
    for x, d in zip(XS, DS):
        v = (x, 0.0)
        arm(c, v, 0, L)
        arm(c, v, d, L)
        if d == 90:
            c.right_angle(v, polar(v, 1, 0), polar(v, 1, 90), s=7, color="accent")
        else:
            c.angle(v, polar(v, 1, 0), polar(v, 1, d), r=10, color="accent")
        c.text((x + 0.6, -0.45), f"{d}°", size="normalsize")
