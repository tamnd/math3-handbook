"""S5, Chapter 2, fig:line-strip-to-line. A strip of one whole in 4 equal parts with 3 parts shaded, over the number
line from 0 to 1 in quarters. The left end of the strip is at 0 and its right end at 1; a dashed line goes down from the
end of the shading to the point 3/4.

Method: the strip and the line share one unit, so the cut k/4 of the strip is over the tick k/4 of the line; the
program checks that the shading ends at 3/4.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, kid, numline, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

U = 7.0
N, K = 4, 3


@figure("s5-line-strip-to-line", size=(FULL, 1.9), alt="A strip in four equal parts with three parts shaded, over a number line from 0 to 1 marked in quarters. A dashed line goes down from the end of the shading to a dot at three quarters.")
def strip_to_line(c):
    kid(c)
    xs = strip(c, N, K, at=(0, 0.9), length=U, h=0.7)
    X = numline(c, 0, 1, N, unit=U)
    assert abs(xs[K] - X(F(K, N))) < 1e-9
    c.segment((xs[K], 0.9), (xs[K], 0.05), color="accent", width=0.9, dash="dashed")
    dot(c, X(F(K, N)), 0.0)
