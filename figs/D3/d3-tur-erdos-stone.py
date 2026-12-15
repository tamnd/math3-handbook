"""D3, Chapter 8, fig:tur-erdos-stone. The edge density ex(n, H)/binom(n, 2) against n.

For H = K_3 and H = K_4 the values are exact, floor(n^2/4) and t_3(n), and they tend to 1/2 and 2/3 (dashed lines).
For H = C_4 the curve is the upper bound (n/4)(1 + sqrt(4n - 3)) of Reiman over binom(n, 2), and the three dots are
the polarity graphs for p = 2, 3, 5, which are lower bounds; both tend to 0. The method: the program computes the
values, checks the polarity counts p(p + 1)^2/2 on p^2 + p + 1 vertices, and checks that each dot lies under the curve.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from turkit import t  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

NS = range(4, 41)


def dens(m, n):
    return m / (n * (n - 1) / 2)


K3 = [(n, dens(t(n, 2), n)) for n in NS]
K4 = [(n, dens(t(n, 3), n)) for n in NS]
X = 20  # the plot draws n / X on the horizontal axis, so that both axes have a similar length


def xy(pts):
    return [(n / X, y) for n, y in pts]


def reiman(n):
    return min(1.0, dens(n / 4 * (1 + math.sqrt(4 * n - 3)), n))


POL = [(p * p + p + 1, dens(p * (p + 1) ** 2 // 2, p * p + p + 1)) for p in (2, 3, 5)]
assert all(t(n, 2) == n * n // 4 for n in NS)
assert all(y <= reiman(n) for n, y in POL)
assert all(abs(y - 0.5) < 0.1 for n, y in K3 if n >= 10) and abs(K4[-1][1] - 2 / 3) < 0.02

ALT = ("A plot with n from 4 to 40 on the horizontal axis and the density from 0 to 1 on the vertical axis. A curve "
       "for K4 falls toward a dashed line at 2/3, a curve for K3 falls toward a dashed line at 1/2, and a curve for "
       "C4 falls toward 0, with three dots under it at n = 7, 13 and 31.")


@figure("d3-tur-erdos-stone", size=(WIDE * 0.85, 2.2), alt=ALT)
def erdos_stone(c):
    c.axes(0, 42 / X, 0, 1.0, xlabel="n", ylabel=r"\operatorname{ex}(n, H) / \tbinom{n}{2}",
           xticks=[k / X for k in (10, 20, 30, 40)], xticklabels=["10", "20", "30", "40"], yticks=[0.5, 1],
           yticklabels=["1/2", "1"])
    for y in (0.5, 2 / 3):
        c.segment((0, y), (42 / X, y), color="muted", dash="dashed", width=style.CTRL)
    c.curve(xy(K4), color="series1", dash=style.SERIES_DASH[0])
    c.curve(xy(K3), color="series2", dash=style.SERIES_DASH[1])
    c.curve([(n / X, reiman(n)) for n in [4 + k * 0.2 for k in range(181)]], color="series3",
            dash=style.SERIES_DASH[2])
    for n, y in POL:
        c.point((n / X, y), color="series3", r=2.2)
    c.label((40 / X, 2 / 3), "K_4", pos="above left", color="series1")
    c.label((40 / X, 0.5), "K_3", pos="above left", color="series2")
    c.label((40 / X, reiman(40)), "C_4", pos="above left", color="series3")
    c.label((0, 2 / 3), "2/3", pos="left", size="footnotesize")
