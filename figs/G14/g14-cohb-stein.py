"""G14, Chapter 8, fig:cohb-stein. A proper map with two components in the general fibre, and its factorization.

The picture of Y' over Y is the curve w^2 = t, drawn over the t-axis, as in the example of the square root.
"""

import numpy as np

from mhb.figlib import FULL, figure

TOP = 2.2
T0 = 1.5                              # the marked point of Y
POINTS = (np.sqrt(T0), -np.sqrt(T0))
assert np.allclose(np.square(POINTS), T0)
w = np.linspace(-np.sqrt(TOP), np.sqrt(TOP), 81)
S = 0.75                              # the scale of w in the picture

ALT = ("Three pictures from left to right. X is a bent sheet over the curve Y', and two separate vertical lines in it "
       "lie over one point of Y. Y' is a curve like a parabola on its side with two marked points. Y is a line with "
       "one marked point. The arrow f' goes from X to Y', and the arrow g goes from Y' to Y.")


@figure("g14-cohb-stein", size=(FULL, 2.6), alt=ALT)
def stein(c):
    x1, x2, h = 5.0, 9.6, 1.1
    low = np.stack([w * w, S * w - h / 2], axis=1)
    high = low + np.array([0.0, h])
    front = w <= 0
    for part, k in ((~front | (w == 0), 0.93), (front, 0.86)):
        c.region(np.concatenate([low[part], high[part][::-1]]), color="series1", k=k)
    c.polyline(low, color="ink", width=0.9)
    c.polyline(high, color="ink", width=0.9)
    for e in (0, -1):
        c.segment(tuple(low[e]), tuple(high[e]), color="ink", width=0.9)
    c.segment((0, -h / 2), (0, h / 2), color="ink", width=0.9)
    for p, col in zip(POINTS, ("series2", "series3")):
        c.segment((T0, S * p - h / 2), (T0, S * p + h / 2), color=col, width=2.0)
        c.point((x1 + T0, S * p), color=col, r=3.0)
    c.polyline(np.stack([x1 + w * w, S * w], axis=1), color="series1", width=1.6)
    c.segment((x2 - 0.3, 0), (x2 + TOP, 0), color="ink", width=1.2)
    c.point((x2 + T0, 0), color="ink", r=3.0)
    c.arrow((TOP + 0.5, 0), (x1 - 0.5, 0), width=1.0)
    c.label((0.5 * (TOP + x1), 0.08), "f'", pos="above", size="small")
    c.arrow((x1 + TOP + 0.4, 0), (x2 - 0.7, 0), width=1.0)
    c.label((0.5 * (x1 + TOP + x2) - 0.15, 0.08), "g", pos="above", size="small")
    for x, name in ((0.5 * TOP, "X"), (x1 + 0.5 * TOP, "Y'"), (x2 + 0.5 * TOP, "Y")):
        c.label((x, -1.85), name, pos="below", size="small")
