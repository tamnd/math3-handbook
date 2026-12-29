"""F10, Chapter 4, fig:gira-irrational. Two classes of R/Q on the line from 0 to 2.

The class of 0 is the set of the rationals; the figure shows the rationals in [0, 2] with denominator at most 12. The
class of sqrt(2) is sqrt(2) + Q; the figure shows the points sqrt(2) + s in [0, 2] for the same rationals s. The
program checks that the two sets of points are disjoint and that each of the eight intervals [k/4, (k+1)/4] of
[0, 2] contains points of both classes.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

QMAX = 12
R2 = math.sqrt(2)
RATS = sorted({Fraction(p, q) for q in range(1, QMAX + 1) for p in range(-2 * q, 2 * q + 1)})
ZERO = [float(s) for s in RATS if 0 <= s <= 2]
ROOT = [R2 + float(s) for s in RATS if 0 <= R2 + float(s) <= 2]
assert min(abs(x - y) for x in ZERO for y in ROOT) > 1e-6       # sqrt(2) is not rational
for k in range(8):
    lo, hi = k / 4, (k + 1) / 4
    assert any(lo <= x <= hi for x in ZERO) and any(lo <= x <= hi for x in ROOT), k

ALT = ("A number line from 0 to 2 with ticks at the quarters. Above the line, small dark dots mark the rationals with "
       "denominator at most 12. Below the line, small colored dots mark the numbers root 2 plus such a rational. "
       "Both rows of dots are dense in every quarter of the line.")


@figure("f10-gira-irrational", size=(FULL * 0.95, 1.3), aspect="auto", alt=ALT)
def irrational(c):
    c.view(-0.12, 2.12, -0.85, 0.45)
    c.segment((0, 0), (2, 0), color="muted", width=0.6)
    for k in range(9):
        c.segment((k / 4, -0.06), (k / 4, 0.06), color="muted", width=0.6)
    for k in (0, 4, 8):
        c.label((k / 4, -0.06), str(k // 4), pos="below", size="footnotesize")
    c.scatter([(x, 0.18) for x in ZERO], color="ink", r=1.0)
    c.scatter([(x, -0.42) for x in ROOT], color="accent", r=1.0)
    c.point((R2, -0.42), color="accent", r=2.0, label="\\sqrt{2}", pos="below", size="footnotesize")
    c.text((2.08, 0.18), "class of 0", pos="right", size="footnotesize")
    c.text((2.08, -0.42), "class of $\\sqrt{2}$", pos="right", size="footnotesize")
