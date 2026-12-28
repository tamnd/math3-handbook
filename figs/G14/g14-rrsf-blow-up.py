"""G14, Chapter 7, fig:rrsf-blow-up. The node y^2 = x^2(x + 1) and its strict transform s^2 = x + 1 with y = sx."""

import numpy as np

from mhb.figlib import FULL, figure

S, K = 7.6, 1.25
T = np.linspace(-1.45, 1.45, 121)
X, Y = T * T - 1, T * (T * T - 1)
assert np.allclose(Y ** 2, X ** 2 * (X + 1)) and np.allclose(Y, T * X)
AT_E = [s for s in (-1, 1) if s * s == 0 + 1]                        # the points of the strict transform with x = 0
M = len(AT_E)
assert M == 2 and M * M == 4 and M * (M - 1) // 2 == 1               # C'.E, the drop of the square and of the genus

ALT = ("Left: a parabola C' that meets the vertical line E in two points, one above and one below. An arrow with the "
       "letter pi leads to the right. Right: the curve C crosses itself in the point x. The two branches have the colors "
       "of the two points on E.")


@figure("g14-rrsf-blow-up", size=(FULL, 2.4), alt=ALT)
def blow_up(c):
    c.segment((0, -1.75 * K), (0, 1.75 * K), color="series3", width=1.5)
    c.label((0, 1.78 * K), "E", pos="above", size="small", color="series3")
    for a, b, col in ((-1.45, -0.5, "series2"), (-0.5, 0.5, "muted"), (0.5, 1.45, "series1")):
        t = np.linspace(a, b, 41)
        c.polyline([(1.6 * K * (u * u - 1), K * u) for u in t], color=col, width=1.4)
        c.polyline([(S + K * (u * u - 1), K * u * (u * u - 1)) for u in t], color=col, width=1.4)
    for s, col in ((1, "series1"), (-1, "series2")):
        c.point((0, K * s), color=col, r=2.8)
    c.label((-1.62 * K, 0), "C'", pos="left", size="small")
    c.point((S, 0), color="series3", r=2.8)
    c.label((S + 0.18, 0), "x", pos="right", size="small", color="series3")
    c.label((S - K - 0.05, 0), "C", pos="left", size="small")
    c.arrow((3.0, 0), (4.7, 0), width=0.9)
    c.label((3.85, 0.08), r"\pi", pos="above", size="small")
