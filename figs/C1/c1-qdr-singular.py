"""C1, Chapter 6, fig:qdr-singular. A singular integrand, with and without a change of variable.

The integral of x^(-1/2) cos x over [0, 1] by Gauss-Legendre with n nodes, and the same integral after x = t^2,
which turns it into the integral of 2 cos(t^2) over [0, 1]. The reference is Gauss with 30 nodes on the smooth form.
The program checks that n times the first error stays between 0.8 and 1.0 for n = 8, ..., 128 (the error falls
only like 1/n), and that the second error is below 1e-13 from n = 8 on.
"""

import math

from _c1 import logaxes
from _qdr import gauss
from mhb.figlib import FULL, figure, style

IS = gauss(lambda t: 2 * math.cos(t * t), 0, 1, 30)
NS = [2, 4, 8, 16, 32, 64, 128]
RAW = {n: abs(gauss(lambda x: math.cos(x) / math.sqrt(x), 0, 1, n) - IS) for n in NS}
SUB = {n: abs(gauss(lambda t: 2 * math.cos(t * t), 0, 1, n) - IS) for n in NS}
assert all(0.8 < n * RAW[n] < 1.0 for n in NS if n >= 8), [n * RAW[n] for n in NS]
assert all(SUB[n] < 1e-13 for n in NS if n >= 8)


def y(v):
    return max(math.log10(v), -16) if v > 0 else -16


L2 = math.log10(2)
ALT = ("A plot of the error against the number of nodes n from 2 to 128, both on scales of powers of ten. The black "
       "dots for x^(-1/2) cos x fall along a straight line of slope -1, from 0.35 to about 0.007. The accent dots "
       "after the change of variable fall steeply to about 5 times 10^-14 at n = 8 and are at the rounding level "
       "from n = 16 on.")


@figure("c1-qdr-singular", size=(FULL, 2.1), aspect="auto", alt=ALT)
def singular(c):
    logaxes(c, 0, 2.2, -16, 0, xlabel="n", xticks=[0, 1, 2], yticks=[-16, -12, -8, -4, 0], over=0.05)
    c.polyline([(math.log10(n), y(RAW[n])) for n in NS], color="ink", width=style.VECTOR)
    c.polyline([(math.log10(n), y(SUB[n])) for n in NS], color="accent", width=style.VECTOR)
    for n in NS:
        c.point((math.log10(n), y(RAW[n])), r=1.4)
        c.point((math.log10(n), y(SUB[n])), r=1.4, color="accent")
    c.label((math.log10(32), y(RAW[32])), r"x^{-1/2} \cos x", pos="above", size="footnotesize", gap=4)
    c.label((math.log10(4), y(SUB[4])), r"2 \cos t^2", pos="right", size="footnotesize", color="accent", gap=4)
