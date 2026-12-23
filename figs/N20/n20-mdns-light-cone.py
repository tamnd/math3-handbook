"""N20, Chapter 5, fig:mdns-light-cone. A profile of the light cone with three balls, and the mass of a ball on each sheet.

For a point with |a'| = 1 the program integrates the mass on the upper and on the lower sheet over rho = |x'|, with the lengths of
v = 1 - cos(beta) from the text. It checks that the sum is 4 pi r^3/3 for each radius, and that the lower sheet begins at r = sqrt(2).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def masses(r, n=20000):
    a = r / math.sqrt(2)
    lo, hi = max(0.0, 1 - a), 1 + a
    rho = lo + (np.arange(n) + 0.5) * (hi - lo) / n
    v = (2 * a * a - 2 * (rho - 1) ** 2) / (2 * rho)
    f = 2 * math.pi * math.sqrt(2) * rho ** 2 * (hi - lo) / n
    return float((f * np.clip(v, 0, 2)).sum()), float((f * np.clip(v - 2, 0, 2)).sum())


RS = np.linspace(0.02, 2.6, 87)
UP, DOWN = zip(*(masses(r) for r in RS))
for r, a, b in zip(RS, UP, DOWN):
    assert abs(a + b - 4 * math.pi / 3 * r ** 3) < 1e-3 * max(1, r ** 3)
    assert (b < 1e-9) == (r <= math.sqrt(2) + 1e-9)
SMALL, LARGE = 0.55, 1.75
ALT = ("Two panels. (a) Two rays from the origin at 45 degrees above and below the horizontal axis. A half circle is drawn around the origin. "
       "Around a point a of the upper ray there are two circles. The small one meets only the upper ray, and the large one, cut off at the vertical axis, meets both. "
       "(b) Three curves over r from 0 to 2.6: the mass on the upper sheet, the mass on the lower sheet, which starts at the "
       "square root of 2, and the sum.")


def clipped(center, r):
    a = np.linspace(0, 2 * math.pi, 721)
    x, y = center[0] + r * np.cos(a), center[1] + r * np.sin(a)
    k = int(np.argmin(np.where(x >= 0, 0, 1))) if (x >= 0).all() else int(np.argmax(x < 0))
    x, y = np.roll(x[:-1], -k), np.roll(y[:-1], -k)
    keep = x >= 0
    pts = [(float(p), float(q)) for p, q, s in zip(x, y, keep) if s]
    return pts, not (~keep).any()


@figure("n20-mdns-light-cone", size=(FULL * 0.95, 2.7), panels=2, share=False, ratios=[1, 1.35], alt=ALT)
def draw(one, two):
    e = 2.75
    one.axes(0, 2.95, -2.2, 2.95, xlabel="|x'|", ylabel="x_4", xticks=(), yticks=(), over=0.2, zero="")
    one.segment((0, 0), (e, e), color="series1", width=1.5)
    one.segment((0, 0), (2.1, -2.1), color="series2", width=1.5)
    for c, r in (((0, 0), 0.6), ((1, 1), SMALL), ((1, 1), LARGE)):
        pts, whole = clipped(c, r)
        one.path(pts, color="ink", width=0.8, closed=whole)
    one.point((1, 1), r=1.8)
    one.label((1, 1), "a", pos="below right", gap=3)
    one.point((0, 0), r=1.8)
    one.label((0, 0), "0", pos="left", gap=4)
    two.aspect = "auto"
    two.axes(0, 2.6, 0, 74, xlabel="r", ylabel="", xticks=[1, 2], yticks=[20, 40, 60], over=0.12)
    two.path(list(zip(RS, [a + b for a, b in zip(UP, DOWN)])), color="ink", width=1.2)
    two.path(list(zip(RS, UP)), color="series1", width=1.2)
    two.path(list(zip(RS, DOWN)), color="series2", width=1.2)
    two.segment((math.sqrt(2), 0), (math.sqrt(2), 26), color="muted", width=0.5, dash="dashed")
    two.label((math.sqrt(2), 26), r"\sqrt2", pos="above", gap=3)
    two.label((2.42, 4 * math.pi / 3 * 2.42 ** 3), r"\tfrac{4\pi}{3} r^3", pos="left", gap=6)
    two.text((RS[-1], UP[-1]), "upper sheet", pos="right", color="series1")
    two.text((RS[-1], DOWN[-1]), "lower sheet", pos="right", color="series2")
