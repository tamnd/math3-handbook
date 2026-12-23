"""N16, Chapter 10, fig:edc-opening. One orbit of (x, y) -> (x, y + x) on each of four circles.

The rule for the values, fixed before the run: x = 1/3, and the fractional parts of the square roots of the first
three primes 2, 3, 5, in increasing order. Each orbit starts at y = 0 and has 60 points. The program asserts that
the orbit of x = 1/3 has three points, that the three others have 60 different points, and that each gap between
neighbors on these circles is less than 3/60.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

M = 60
ROWS = [(math.sqrt(5) - 2, r"x = \sqrt5 - 2"), (Fraction(1, 3), r"x = \tfrac13"), (math.sqrt(2) - 1, r"x = \sqrt2 - 1"),
        (math.sqrt(3) - 1, r"x = \sqrt3 - 1")]
assert [float(x) for x, _ in ROWS] == sorted(float(x) for x, _ in ROWS)
ORBITS = []
for x, _ in ROWS:
    ys = sorted({n * x % 1 for n in range(M)})
    if x == Fraction(1, 3):
        assert ys == [0, Fraction(1, 3), Fraction(2, 3)]
    else:
        assert len(ys) == M
        assert max(b - a for a, b in zip(ys, ys[1:] + [ys[0] + 1])) < 3 / M
    ORBITS.append([float(y) for y in ys])

ALT = ("Four circles in a row, with the values of x under them. The circle of x = 1/3 has three points at equal "
       "distances. Each of the other three circles has 60 points that lie all around it.")


@figure("n16-edc-opening", size=(FULL * 0.95, 1.7), alt=ALT)
def opening(s):
    for i, ((_, name), ys) in enumerate(zip(ROWS, ORBITS)):
        cx = 2.7 * i
        s.circle((cx, 0), 1.0, color="muted", width=0.5)
        for y in ys:
            s.point((cx + math.cos(2 * math.pi * y), math.sin(2 * math.pi * y)), color="accent",
                    r=2.4 if len(ys) == 3 else 1.2)
        s.label((cx, -1.12), name, pos="below", size="footnotesize", gap=4)
