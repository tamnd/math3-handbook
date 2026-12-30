"""F12, Chapter 3, fig:eucl-eudoxus. Definition 5 of Elements V for a : b = c : d, where a, b are the side and
the diagonal of one square and c, d those of a larger square. With n = 5 the multiple na falls between 3b and
4b, and nc falls between 3d and 4d: the multiples lie alike. The program checks the order of the multiples on
both lines for every m and n up to 12."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

r2 = math.sqrt(2)
a, b = 1.0, r2
c, d = 1.5, 1.5 * r2
N = 5
for n in range(1, 13):
    for m in range(1, 13):
        assert (n * a < m * b) == (n * c < m * d) and (n * a > m * b) == (n * c > m * d)
assert 3 * b < N * a < 4 * b and 3 * d < N * c < 4 * d
S = 0.62  # drawing scale
Y1, Y2 = 1.0, 0.0

ALT = ("Two horizontal lines. On the upper line, ticks mark the multiples b, 2b, 3b and 4b of a diagonal b, and "
       "a dot marks 5a, five times the side a; the dot lies between 3b and 4b. On the lower line, ticks mark d, "
       "2d, 3d and 4d for the diagonal d of a larger square, and the dot 5c lies between 3d and 4d.")


@figure("f12-eucl-eudoxus", size=(4.6, 1.3), aspect="equal", alt=ALT)
def draw(cv):
    for y, unit, side, nm in ((Y1, b, a, ("b", "a")), (Y2, d, c, ("d", "c"))):
        top = 4 * unit * S
        cv.segment((0, y), (top + 0.15, y), color="ink", width=style.AXIS)
        cv.tick((0, y), length=4)
        for m in range(1, 5):
            cv.tick((m * unit * S, y), length=4)
            lab = nm[0] if m == 1 else f"{m}{nm[0]}"
            cv.label((m * unit * S, y), lab, pos="below", size="footnotesize")
        cv.point((N * side * S, y), f"{N}{nm[1]}", pos="above", color="series1")
        cv.region([(3 * unit * S, y - 0.04), (4 * unit * S, y - 0.04), (4 * unit * S, y + 0.04),
                   (3 * unit * S, y + 0.04)], color="series1")
