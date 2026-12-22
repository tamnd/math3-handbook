"""C1, Chapter 1, fig:flp-rounding. The relative error of rounding to double precision, in units of u.

The program draws 1,200 real numbers x in [1, 8] with 80 binary digits each, as exact fractions, rounds each with
float() (which rounds to nearest), and plots |fl(x) - x| / (u x) against x. It checks that every value is at most
1, the bound of the theorem, and at most 2^E / x, the bound half a gap gives in [2^E, 2^(E+1)); that envelope is the
accent curve. The error is largest just above a power of 2.
"""

import random
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style

U = Fr(1, 2 ** 53)
rng = random.Random(3)
PTS = []
for _ in range(1200):
    x = 1 + Fr(7 * rng.getrandbits(80), 2 ** 80)
    r = abs(Fr(float(x)) - x) / (U * x)
    E = 0 if x < 2 else (1 if x < 4 else 2)
    assert r <= 1 and r <= Fr(2 ** E) / x
    PTS.append((float(x), float(r)))
assert max(r for _, r in PTS) > 0.9

ALT = ("A cloud of 1,200 dots over x from 1 to 8, with heights between 0 and 1. Over each interval [1, 2), [2, 4) "
       "and [4, 8) a curve falls from 1 to 1/2; the dots fill the region under it evenly. No dot is above 1.")


@figure("c1-flp-rounding", size=(FULL, 2.0), aspect="auto", alt=ALT)
def rounding(c):
    c.axes(1, 8.1, 0, 1.08, xlabel="x", ylabel="", xticks=range(1, 9), yticks=[0, 0.5, 1],
           yticklabels=["0", "u/2", "u"], origin=(1, 0), zero="", grid=True, over=0.15)
    for x, r in PTS:
        c.point((x, r), r=0.45, color="ink")
    for E in range(3):
        a, b = 2 ** E, 2 ** (E + 1)
        c.curve([(a + (b - a) * t / 60, 2 ** E / (a + (b - a) * t / 60)) for t in range(61)], color="accent",
                width=style.CURVE)
