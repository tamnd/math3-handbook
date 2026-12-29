"""D15, Chapter 2, fig:bins-median. (a) Five estimates of a number theta on a line: three lie in the good interval
[theta - eps, theta + eps] and two lie outside, one on each side, and the median is the middle one of the three good
ones. (b) The exact probability P(Bin(2k + 1, 1/4) >= k + 1) that the median of 2k + 1 copies is bad, against the
bound exp(-(2k + 1)/8) of prop:bins-median-trick, as log10 values for 2k + 1 = 1, 3, ..., 121.

The program checks that the median of the five points lies in the interval, that the exact probability is below the
bound for every k, and the values 0.1035 and 0.5353 at 2k + 1 = 5.
"""

import math
from fractions import Fraction

from mhb.figlib import figure, style

THETA, EPS = 0.0, 1.0
EST = [-2.1, -0.6, 0.15, 0.7, 1.7]
MED = sorted(EST)[2]
assert abs(MED - THETA) <= EPS and sum(abs(x - THETA) <= EPS for x in EST) == 3


def bad(k):
    n = 2 * k + 1
    return float(sum(Fraction(math.comb(n, j) * 3 ** (n - j), 4 ** n) for j in range(k + 1, n + 1)))


NS = list(range(1, 122, 2))
EXACT = [math.log10(bad((n - 1) // 2)) for n in NS]
BOUND = [-n / 8 / math.log(10) for n in NS]
assert all(e < b for e, b in zip(EXACT, BOUND))
assert math.isclose(bad(2), 0.1035, abs_tol=5e-5) and math.isclose(math.exp(-5 / 8), 0.5353, abs_tol=5e-5)
assert -9 < min(EXACT) < -8.5

ALT = ("Two panels. Left: a number line with a shaded interval from theta minus epsilon to theta plus epsilon, "
       "and five dots: two hollow dots outside the interval, one on each side, and three filled dots inside it. The middle dot of the "
       "five, inside the interval, is larger and is marked as the median. Right: log10 of probabilities against "
       "the number of copies from 1 to 121. A solid curve of the exact probability lies below a dashed straight "
       "line of the bound, and both fall, the exact curve to below minus 8.5 and the line to about minus 6.6.")


@figure("d15-bins-median", size=(5.3, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def draw(a, b):
    a.view(-2.6, 2.6, -0.8, 0.9)
    a.region([(-EPS, -0.12), (EPS, -0.12), (EPS, 0.12), (-EPS, 0.12)], color="series2", k=0.75)
    a.segment((-2.5, 0), (2.5, 0), color="ink", width=style.AXIS)
    for x, lab in [(-EPS, r"\theta - \varepsilon"), (THETA, r"\theta"), (EPS, r"\theta + \varepsilon")]:
        a.tick((x, 0), (0, 1))
        a.label((x, 0), lab, pos="below", size="footnotesize", gap=6)
    for x in EST:
        a.point((x, 0.3), r=1.8, color="series1" if abs(x - THETA) <= EPS else "series3",
                hollow=abs(x - THETA) > EPS)
    a.point((MED, 0.3), r=2.6, color="series1")
    a.label((MED, 0.3), r"\text{median}", pos="above", size="footnotesize", gap=4)
    a.caption = "five estimates"
    b.axes(0, 125, -9, 0, xlabel="2k+1", ylabel="", xticks=[25, 50, 75, 100], yticks=[-8, -6, -4, -2, 0],
           yticklabels=["10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"], over=0.3, origin=(0, -9), zero="")
    b.curve(list(zip(NS, EXACT)), color="ink", width=style.CURVE)
    b.curve(list(zip(NS, BOUND)), color="series1", width=style.CURVE, dash="dashed")
    b.label((NS[49], BOUND[49]), r"e^{-(2k+1)/8}", pos="above right", size="footnotesize", gap=2)
    b.caption = "probability of a bad median"
