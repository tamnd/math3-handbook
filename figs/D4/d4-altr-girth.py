"""D4, Chapter 2, fig:altr-girth. Few short cycles in G(n, p) with p = n^(theta - 1).

The mean number of cycles of length k in G(n, p) is (n)_k p^k / (2k). The curves show the mean number of cycles of
length 3 and 4, divided by n/2, against log10 n, for theta = 1/8, 1/6 and 1/5. The method: the program computes the
ratio at 141 points from n = 10 to n = 10^8, checks that each curve decreases from n = 100 on, and checks that the ratio
divided by n^(4 theta - 1) is near 1/4 at n = 10^12.
"""

import math

from mhb.figlib import WIDE, figure, style

THETAS = [(1 / 8, "1/8", "series1", "solid"), (1 / 6, "1/6", "series2", "dashed"), (1 / 5, "1/5", "series3",
                                                                                     "dotted")]


def falling(n, k):
    return math.prod(n - i for i in range(k))


def ratio(n, theta):
    p = n ** (theta - 1)
    mean = sum(falling(n, k) * p ** k / (2 * k) for k in (3, 4))
    return mean / (n / 2)


XS = [1 + 7 * i / 140 for i in range(141)]
CURVES = {t: [(x, ratio(10 ** x, t)) for x in XS] for t, *_ in THETAS}
for t, pts in CURVES.items():
    assert all(b[1] < a[1] for a, b in zip(pts[20:], pts[21:]))
    assert abs(ratio(10 ** 12, t) / (10 ** 12) ** (4 * t - 1) - 0.25) < 0.02
assert max(p[1] for pts in CURVES.values() for p in pts) < 0.2

ALT = ("A plot against log10 of n, from 1 to 8, of three curves, for theta = 1/8, 1/6 and 1/5. They start at about "
       "0.10, 0.13 and 0.18 at n = 10. The curve for 1/5 first rises a little, and then all three fall toward 0. The "
       "curve for 1/8 is near 0 from n = 10^4 on, and the curve for 1/5 falls the slowest.")


@figure("d4-altr-girth", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def girth(c):
    c.axes(0, 8.2, 0, 0.2, xlabel=r"\log_{10} n", ylabel="", xticks=[2, 4, 6, 8], yticks=[0.1, 0.2])
    for t, name, col, dash in THETAS:
        pts = CURVES[t]
        c.curve(pts, color=col, dash=dash)
        c.label(pts[0], name, pos="left", size="footnotesize", color=col)
