"""A7, Chapter 8, fig:acmp-filtration. The submodules M, IM, I^2 M, I^3 M as discs around 0, for M = Z and I = (5).

An integer stands in the ring between two circles that its divisibility by 5 names. The program checks the place of
each integer.
"""

import math

from mhb.figlib import WIDE, figure, tint

R = [1.75, 1.3, 0.87, 0.45]
#          integer: (radius, angle in degrees)
PLACES = {0: (0.0, 0), 125: (0.24, -60), 25: (0.66, 0), -50: (0.66, 200), 5: (1.08, -30), 10: (1.08, 150),
          -15: (1.08, 235), 1: (1.52, 10), 2: (1.52, 170), 57: (1.52, 285), -7: (1.52, 45)}


def floor(a):
    """The largest n <= 3 with a in (5^n)."""
    return max(n for n in range(4) if a % 5 ** n == 0)


for a, (r, _) in PLACES.items():
    n = floor(a)
    assert r < R[n] - 0.1 and (n == 3 or r > R[n + 1] + 0.1)

ALT = ("Four nested discs around the point 0, labeled M, IM, I^2 M and I^3 M from the outside in. The innermost disc has "
       "0 and 125, the next ring 25 and -50, the next 5, 10 and -15, the outer ring 1, 2, 57 and -7.")
COL = "accent"


@figure("a7-acmp-filtration", size=(WIDE * 0.75, 3.1), alt=ALT)
def filtration(c):
    for n, r in enumerate(R):
        c.circle((0, 0), r, color=COL, width=0.8, fill=tint(COL, 0.94 - 0.09 * n))
        name = ["M", "IM", "I^2M", "I^3M"][n]
        c.label((0, r - 0.17), name, pos="center", size="scriptsize", color="muted")
    for a, (r, deg) in PLACES.items():
        p = (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))
        c.point(p, str(a), pos="below" if a else "left", color=COL if a else "ink", size="scriptsize", r=2.2 if a == 0 else 1.6)
