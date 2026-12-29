"""D9, Chapter 2, fig:infl-isoperimetry. The lower bounds 2 a log2(1/a) of the edge isoperimetric inequality and
4 a (1 - a) of the inequality of Poincare against the measure a = mu(A), with the points (mu(A), I[f]) of all 2^16
functions f on 4 bits, where f = -1 on A.

The program computes the 80 different points, checks that each point lies on or above both curves, and finds the
points on the first curve: the subcubes, at a = 1/16, 1/8, 1/4 and 1/2.
"""

import math
from fractions import Fraction

from mhb.figlib import figure, style

N = 4
M = 1 << N


def total(mask):
    """I[f] for f = -1 on the set mask: the number of ordered pairs (x, i) with f(x) != f(x^i), over 2^n."""
    c = sum(1 for x in range(M) for i in range(N) if (mask >> x & 1) != (mask >> (x ^ (1 << i)) & 1))
    return Fraction(c, M)


PTS = {(Fraction(bin(m).count("1"), M), total(m)) for m in range(1 << M)}
assert len(PTS) == 80


def iso(a):
    return 0.0 if a in (0, 1) else 2 * a * math.log2(1 / a)


def poin(a):
    return 4 * a * (1 - a)


assert all(float(i) >= iso(float(a)) - 1e-12 and float(i) >= poin(float(a)) - 1e-12 for a, i in PTS)
ON = sorted(a for a, i in PTS if 0 < a < 1 and abs(float(i) - iso(float(a))) < 1e-12)
assert ON == [Fraction(1, 16), Fraction(1, 8), Fraction(1, 4), Fraction(1, 2)]

ALT = ("A plot over the measure from 0 to 1. A solid curve rises from 0, passes height 1 at one quarter and has its top near "
       "1.06. It falls through height 1 at one half and reaches 0 at 1. A dashed parabola rises from 0 to 1 at one half and falls to 0 at "
       "1, below the solid curve before one half. Many small dots lie on or above both curves, up to height 4. "
       "A legend at the upper right names the two curves. Four larger dots sit on the solid curve at one "
       "sixteenth, one eighth, one quarter and one half.")


@figure("d9-infl-isoperimetry", size=(4.25, 2.6), aspect="auto", alt=ALT)
def isoperimetry(c):
    c.axes(0, 1, 0, 4.2, xlabel=r"\alpha", ylabel=r"\mathbf{I}[f]", xticks=[0.25, 0.5, 0.75, 1],
           xticklabels=[r"\frac14", r"\frac12", r"\frac34", "1"], yticks=[1, 2, 3, 4], over=0.06)
    c.curve([(k / 400, iso(k / 400)) for k in range(401)], color="series1", width=style.CURVE)
    c.curve([(k / 400, poin(k / 400)) for k in range(401)], color="series2", width=style.VECTOR, dash="dashed")
    c.scatter([(float(a), float(i)) for a, i in PTS], color="muted", r=1.3)
    for a in ON:
        c.point((float(a), iso(float(a))), color="series1", r=2.4)
    c.segment((0.74, 3.75), (0.82, 3.75), color="series1", width=style.CURVE)
    c.label((0.83, 3.75), r"2\alpha\log_2(1/\alpha)", pos="right", color="series1")
    c.segment((0.74, 3.2), (0.82, 3.2), color="series2", width=style.VECTOR, dash="dashed")
    c.label((0.83, 3.2), r"4\alpha(1-\alpha)", pos="right", color="series2")
