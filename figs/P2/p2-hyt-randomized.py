"""P2, Chapter 6, fig:hyt-randomized (03-hyt-neyman-pearson.md). The sizes of the tests for a binomial count.

X is binomial with n = 10 and p = 1/2 under H0. The test "reject when X >= c" has the size P(X >= c), shown as dots
for c = 6, ..., 10; no c gives 0.05. The randomized tests that reject when X > c and with probability gamma when
X = c have the sizes on the segments between the dots. The size 0.05 is reached with c = 8 and gamma = 0.893. The
program asserts P(X >= 8) = 0.0547, P(X >= 9) = 0.0107 and gamma.
"""

from fractions import Fraction
from math import comb

from mhb.figlib import FULL, figure, style

PMF = [Fraction(comb(10, k), 1024) for k in range(11)]


def tail(c):
    return float(sum(PMF[c:])) if c <= 10 else 0.0


GAMMA = (0.05 - tail(9)) / float(PMF[8])
assert round(tail(8), 4) == 0.0547 and round(tail(9), 4) == 0.0107 and round(GAMMA, 3) == 0.893
SSTAR = 9 - GAMMA  # the position on the axis of the randomized test of size 0.05

ALT = ("Size against the cut point c from 6 to 10. Dots at 0.377, 0.172, 0.055, 0.011 and 0.001 are joined by straight "
       "segments. A dashed horizontal line at 0.05 falls between the dots at c = 8 and c = 9 and meets the segment at a "
       "marked point.")


@figure("p2-hyt-randomized", size=(FULL, 2.0), aspect="auto", alt=ALT)
def randomized(a):
    a.axes(6, 10.4, 0, 0.4, xlabel="c", ylabel="", xticks=[6, 7, 8, 9, 10], yticks=[0.05, 0.1, 0.2, 0.3, 0.4],
           origin=(6, 0), zero="", over=0.03, halo=True)
    pts = [(c, tail(c)) for c in range(6, 11)]
    a.path(pts, color="accent", width=style.CURVE)
    a.segment((6, 0.05), (10.4, 0.05), color="muted", width=style.CONSTR, dash="dashed")
    for c, v in pts:
        a.point((c, v), color="ink")
    a.label((6, tail(6)), "0.377", pos="right", size="footnotesize", halo=True)
    a.label((7, tail(7)), "0.172", pos="above right", size="footnotesize", halo=True)
    a.label((8, tail(8)), "0.055", pos="above right", size="footnotesize", halo=True)
    a.label((9, tail(9)), "0.011", pos="above right", size="footnotesize", halo=True)
    a.point((SSTAR, 0.05), color="accent", r=2.2)
    a.label((SSTAR, 0.05), r"\gamma = 0.893", pos="below left", size="footnotesize", color="accent", halo=True)
