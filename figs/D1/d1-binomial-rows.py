"""D1, Chapter 3, fig:binomial-rows. Rows 10, 40 and 160 of Pascal's triangle as curves, before and after scaling.

(a) The points (k/n, binom(n, k)/2^n) of each row, joined. (b) The same rows with k moved to t = (k - n/2)/(sqrt(n)/2)
and the heights multiplied by sqrt(n)/2, with the bell curve exp(-t^2/2)/sqrt(2 pi) dashed. The method: the program
computes the rows exactly with math.comb, checks that each row sums to 1 after division by 2^n, that the mean of k is
n/2 and the mean of (k - n/2)^2 is n/4, and that in panel (b) each row is within 0.03 of the bell curve at its points.
"""

from fractions import Fraction
from math import comb, exp, pi, sqrt

from mhb.figlib import FULL, figure

NS = [10, 40, 160]
COL = {10: "series1", 40: "series2", 160: "series3"}
for n in NS:
    w = [Fraction(comb(n, k), 2 ** n) for k in range(n + 1)]
    assert sum(w) == 1
    assert sum(k * x for k, x in enumerate(w)) == Fraction(n, 2)
    assert sum((k - Fraction(n, 2)) ** 2 * x for k, x in enumerate(w)) == Fraction(n, 4)


def bell(t):
    return exp(-t * t / 2) / sqrt(2 * pi)


for n in NS:
    for k in range(n + 1):
        t = (k - n / 2) / (sqrt(n) / 2)
        assert abs(comb(n, k) / 2 ** n * sqrt(n) / 2 - bell(t)) < 0.03

ALT = ("Two panels of curves. (a) Three peaked curves over the interval from 0 to 1, for rows 10, 40 and 160, all "
       "with the peak at one half; the curve for row 10 is the lowest and widest, with a peak near 0.25, and the "
       "curve for row 160 is the highest and narrowest. (b) After shifting and scaling, the three rows nearly lie "
       "on one dashed bell curve over t from minus 3 to 3, with peak about 0.4.")

AX, AY = 2.2, 1.5 / 0.25           # panel (a): inches per unit of k/n and of height
BX, BY = 0.36, 1.5 / 0.4           # panel (b)


@figure("d1-binomial-rows", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def rows(a, b):
    a.segment((0, 0), (AX * 1.05, 0), color="ink", width=0.5, arrow="->")
    a.segment((0, 0), (0, AY * 0.27), color="ink", width=0.5, arrow="->")
    for x in (0, 0.5, 1):
        a.tick((AX * x, 0))
        a.label((AX * x, 0), {0: "0", 0.5: r"\tfrac12", 1: "1"}[x], pos="below", size="footnotesize")
    for y in (0.1, 0.2):
        a.tick((0, AY * y), (1, 0))
        a.label((0, AY * y), "%.1f" % y, pos="left", size="footnotesize")
    a.label((AX * 1.05, 0), "k/n", pos="right", size="footnotesize")
    for n in NS:
        pts = [(AX * k / n, AY * comb(n, k) / 2 ** n) for k in range(n + 1)]
        a.path(pts, color=COL[n], width=1.0)
        if n == 10:
            for p in pts:
                a.point(p, color=COL[n], r=1.2)
    for i, n in enumerate(NS):                     # a legend at the upper right
        y = AY * 0.24 - 0.22 * i
        a.segment((AX * 0.78, y), (AX * 0.88, y), color=COL[n], width=1.0)
        a.label((AX * 0.88, y), r"n = %d" % n, pos="right", size="footnotesize", color=COL[n])
    a.caption = r"$\binom{n}{k}/2^n$ against $k/n$"
    b.segment((-3.6 * BX, 0), (3.8 * BX, 0), color="ink", width=0.5, arrow="->")
    b.segment((-3.6 * BX, 0), (-3.6 * BX, BY * 0.47), color="ink", width=0.5, arrow="->")
    for t in (-3, -2, -1, 1, 2, 3):
        b.tick((BX * t, 0))
        b.label((BX * t, 0), str(t), pos="below", size="footnotesize")
    b.label((0, 0), "0", pos="below", size="footnotesize")
    b.label((3.8 * BX, 0), "t", pos="right", size="footnotesize")
    for y in (0.2, 0.4):
        b.tick((-3.6 * BX, BY * y), (1, 0))
        b.label((-3.6 * BX, BY * y), "%.1f" % y, pos="left", size="footnotesize")
    for n in NS:
        s = sqrt(n) / 2
        pts = [((k - n / 2) / s, comb(n, k) / 2 ** n * s) for k in range(n + 1)]
        pts = [(BX * t, BY * y) for t, y in pts if abs(t) <= 3.5]
        b.path(pts, color=COL[n], width=1.0)
        if n == 10:
            for p in pts:
                b.point(p, color=COL[n], r=1.2)
    b.path([(BX * t / 20, BY * bell(t / 20)) for t in range(-70, 71)], color="ink", width=0.8, dash="dashed")
    b.caption = r"shifted by $n/2$ and scaled by $\sqrt{n}/2$"
