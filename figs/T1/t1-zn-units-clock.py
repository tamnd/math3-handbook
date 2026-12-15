"""T1, Chapter 1, fig:zn-units-clock. The units modulo 20, each joined to its inverse.

The twenty classes sit on a circle, 0 at the top and the numbers going clockwise. The eight units 1, 3, 7, 9, 11,
13, 17, 19 are blue dots; the other classes are hollow. A chord joins each unit to its inverse when the two differ:
3 and 7, and 13 and 17. The units 1, 9, 11 and 19 are their own inverses and carry a ring. The program finds the
inverses by search and checks these facts.
"""

import math
from math import gcd

from mhb.figlib import figure

N = 20
UNITS = [a for a in range(N) if gcd(a, N) == 1]
assert len(UNITS) == 8
INV = {a: next(x for x in range(N) if a * x % N == 1) for a in UNITS}
SELF = [a for a in UNITS if INV[a] == a]
PAIRS = sorted({tuple(sorted((a, INV[a]))) for a in UNITS if INV[a] != a})
assert SELF == [1, 9, 11, 19] and PAIRS == [(3, 7), (13, 17)]


def at(k, r=1.0):
    t = math.radians(90 - 360 * k / N)
    return (r * math.cos(t), r * math.sin(t))


ALT = ("A circle with twenty dots labelled 0 to 19 clockwise, 0 at the top. The dots 1, 3, 7, 9, 11, 13, 17 and 19 "
       "are blue, the others hollow. Chords join 3 to 7 and 13 to 17. The dots 1, 9, 11 and 19 carry a ring.")


@figure("t1-zn-units-clock", size=(2.6, 2.6), alt=ALT)
def clock(c):
    c.circle((0, 0), 1.0, color="light", width=0.5)
    for a, b in PAIRS:
        c.segment(at(a), at(b), color="series1", width=0.9)
    for k in range(N):
        unit = k in UNITS
        c.point(at(k), color="series1" if unit else "muted", hollow=not unit, r=2.0 if unit else 1.6)
        c.label(at(k, 1.2), str(k), pos="center", size="footnotesize", color="series1" if unit else "muted")
        if k in SELF:
            c.circle(at(k), 0.09, color="series1", width=0.7)
