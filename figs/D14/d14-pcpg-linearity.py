"""D14, Chapter 11, fig:pcpg-linearity. Distance and probability of rejection for all functions of four bits.

The program computes the 16 Fourier coefficients of each of the 65536 functions. With the integers w = 16 f^(alpha) the
probability of rejection is (1 - sum w^3 / 16^3) / 2, and the distance is (1 - max w / 16) / 2.
"""

import numpy as np

from mhb.figlib import WIDE, figure

N = 16
CHI = np.array([[1 - 2 * (bin(a & x).count("1") % 2) for x in range(N)] for a in range(N)])
F = 1 - 2 * ((np.arange(1 << N)[:, None] >> np.arange(N)) & 1)
W = F @ CHI
assert ((W ** 2).sum(axis=1) == N * N).all()
REJECT = (N ** 3 - (W ** 3).sum(axis=1)) / (2 * N ** 3)
DIST = (N - W.max(axis=1)) / (2 * N)
PAIRS = sorted(set(zip(DIST.tolist(), REJECT.tolist())))
assert len(F) == 65536 and (REJECT >= DIST - 1e-12).all() and (REJECT >= 3 * DIST - 6 * DIST ** 2 - 1e-12).all()
code = sum(((x & 1) * (x >> 1 & 1) + (x >> 2 & 1) * (x >> 3 & 1)) % 2 << x for x in range(N))
assert (DIST[code], REJECT[code]) == (0.375, 0.46875)
assert len(PAIRS) == 26 and PAIRS[0] == (0.0, 0.0) and PAIRS[-1] == (0.5, 1.0)
ON_CURVE = [(d, r) for d, r in PAIRS if abs(r - (3 * d - 6 * d * d)) < 1e-12]
ON_LINE = [(d, r) for d, r in PAIRS if abs(r - d) < 1e-12]
assert ON_LINE == [(0.0, 0.0)] and ON_CURVE == [(0.0, 0.0), (0.0625, 0.1640625), (0.125, 0.28125), (0.1875, 0.3515625), (0.25, 0.375), (0.3125, 0.3515625)]

ALT = ("Coordinate axes. The horizontal axis is the distance of f from the linear functions, with marks from 1/8 to 1/2. The vertical axis is delta, the probability of rejection, from 0 to 1. "
       "Black points stand in nine columns at the distances 0, 1/16, 2/16 and so on up to 8/16. There are 26 different points for all 65,536 functions. "
       "They begin with one point at the origin, for the linear functions, and end with one point at distance 1/2 and delta 1. "
       "A solid coloured straight line shows delta equal to the distance. A dashed coloured curve shows 3 eta minus 6 eta squared, which rises to 3/8 at distance 1/4 and falls to 0 at distance 1/2. "
       "They cross at distance 1/3. All points lie on or above both. The lowest points of the columns from 0 to 5/16 lie on the dashed curve, and after the crossing the line is the better bound.")


@figure("d14-pcpg-linearity", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 0.52, 0, 1.02, xlabel=r"\mathrm{dist}(f)", ylabel=r"\delta", xticks=[0.125, 0.25, 0.375, 0.5], yticks=[0.25, 0.5, 0.75, 1],
           xticklabels=[r"$\frac{1}{8}$", r"$\frac{1}{4}$", r"$\frac{3}{8}$", r"$\frac{1}{2}$"], over=0.03, zero="0")
    c.function(lambda x: x, 0, 0.5, color="accent", width=1.4)
    c.function(lambda x: 3 * x - 6 * x * x, 0, 0.5, color="accent", width=1.4, dash="dashed")
    c.label((0.5, 0.5), r"\delta = \eta", pos="right", color="accent", size="footnotesize")
    c.label((0.47, 0.17), r"3 \eta - 6 \eta^2", pos="right", color="accent", size="footnotesize")
    c.points(PAIRS, r=1.7)
