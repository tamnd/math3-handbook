"""G16, Chapter 4, fig:lagr-whitney. The Whitney sphere for n = 1, and sections of it for n = 2.

(a) z = cos t (1 + i sin t). The program asserts the area 2/3 of each lobe with its sign, and that the curve is exact.
(b) The points (x_1, y x_1) with x_1^2 + y^2 = 1 - c^2 for c = 0, 0.5, 0.8. The program asserts that they are the
points of the Whitney sphere with q_2 = c.
"""

import math

import numpy as np

from mhb.figlib import figure, style

T = np.linspace(-math.pi / 2, 1.5 * math.pi, 481)


def whitney(x, y):
    """(1 + i y) x as the points (q, p) for x in the rows."""
    return x, y * x


def section(c, t):
    r = math.sqrt(1 - c * c)
    return np.stack([r * np.cos(t), r * r * np.cos(t) * np.sin(t)], axis=-1)


def area(z):
    x, y = np.moveaxis(z, -1, 0)
    return float(np.sum(x[:-1] * y[1:] - x[1:] * y[:-1]) / 2)


R, L = section(0, T[:241]), section(0, T[240:])
assert math.isclose(area(R), 2 / 3, abs_tol=1e-3) and math.isclose(area(L), -2 / 3, abs_tol=1e-3)
SECT = ((0.0, "series1", "solid"), (0.5, "series2", "solid"), (0.8, "series3", "solid"))
for c, _, _ in SECT:
    r = math.sqrt(1 - c * c)
    q, p = whitney(np.array([r * np.cos(T), 0 * T + c]), r * np.sin(T))
    assert np.allclose(q[1], c)
    assert np.allclose(np.stack([q[0], p[0]], axis=-1), section(c, T))
    assert np.allclose(q[0] ** 2 + q[1] ** 2 + (r * np.sin(T)) ** 2, 1)
    assert math.isclose(abs(p[1][0]), c * r, abs_tol=1e-12)      # p_2 at the passage through the middle

ALT = ("Two panels with coordinate axes. On the left a figure eight that lies on its side. Its two lobes are "
       "shaded and carry the number two thirds, and one arrow on each lobe shows the direction. On the right three"
       " figure eights of three sizes cross at the origin. They are labeled 0, 0.5 and 0.8, and the largest has "
       "the label 0.")


def axes(c, x, y):
    c.path([(-1.2, 0), (1.3, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, -0.68), (0, 0.78)], color="ink", width=style.AXIS, arrow="->")
    c.label((1.3, 0), x, pos="below", size="footnotesize")
    c.label((0, 0.78), y, pos="right", size="footnotesize")


@figure("g16-lagr-whitney", size=(5.3, 1.95), panels=2, alt=ALT)
def draw(a, b):
    axes(a, "q", "p")
    a.region(R[::4], color="series1", k=0.8)
    a.region(L[::4], color="series2", k=0.8)
    a.path(section(0, T[:-1:2]), color="series1", width=1.4, closed=True)
    for t in (-0.80, math.pi + 0.80 - 0.1):
        s = np.linspace(t - 0.02, t + 0.1, 5)
        a.path(section(0, s), color="series1", width=1.4, arrow="->")
    for x in (-0.66, 0.66):
        a.label((x, 0), r"\frac23", pos="center", halo=True)
    axes(b, "q_1", "p_1")
    for c, col, dash in SECT:
        z = section(c, T[:-1:2])
        b.path(z, color=col, width=1.3, dash=dash, closed=True)
    for x, c, col in ((0.933, "0", "series1"), (0.735, "0.5", "series2"), (0.42, "0.8", "series3")):
        b.label((x, 0.085), c, pos="center", color=col, size="footnotesize")
    a.caption = "$n = 1$"
    b.caption = r"$n = 2$, sections $q_2 = 0,\ 0.5,\ 0.8$"
