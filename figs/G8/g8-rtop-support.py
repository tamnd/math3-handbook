"""G8, Chapter 9, fig:rtop-support.

(a) The flat cylinder of circumference 1, cut open along the line through p = (0, 0): the left and the right side are the same. The geodesic
c(t) = (t, 0.3), the cut locus of p (dashed), the two shortest geodesics from p to c(1/2), and the point p_1 at the distance 0.2 from p on one of
them. (b) y = d(p, c(t))^2 / 2 and z = (delta + d(p_1, c(t)))^2 / 2 for delta = 0.1 and 0.2, near t = 1/2. The point p_1 has its own cut locus, at t = 0.586 and
t = 0.672, and z is drawn only before it. The program checks z >= y.
"""

import math

import numpy as np

from g8rcurkit import Plot
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

E = np.array([0.5, 0.3])
U = E / np.linalg.norm(E)


def y(t):
    return (min(t, 1 - t) ** 2 + 0.09) / 2


def z(t, d):
    # the shortest curve from p_1 to c(t) near t = 1/2 does not go around the cylinder
    q = np.array([t, 0.3])
    r = min(np.linalg.norm(q - d * U - np.array([j, 0])) for j in (-1, 0, 1))
    return (d + r) ** 2 / 2


for d in (0.1, 0.2):
    assert 0.5 + d * U[0] > (0.585, 0.67)[d > 0.15]
    assert abs(z(0.5, d) - y(0.5)) < 1e-12 and all(z(t, d) >= y(t) - 1e-12 for t in np.linspace(0.2, 0.8, 301))
ALT = ("On the left a vertical strip with the point p at the same height on both sides, a horizontal line above it and a dashed line in the "
       "middle. Two lines go from p to the common point of these lines, and p_1 is on the left one. On the right a curve with a sharp peak "
       "and two smooth curves above it that touch it at the peak.")


@figure("g8-rtop-support", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def picture(a, b):
    lo, hi = -0.28, 0.62
    a.path([(0, lo), (1, lo), (1, hi), (0, hi)], color=None, closed=True, fill=tint("light", 0.5))
    for x in (0, 1):
        a.path([(x, lo), (x, hi)], color="ink", width=0.9)
    a.path([(0.5, lo), (0.5, hi)], color="muted", width=1.0, dash="dashed")
    a.path([(0, 0.3), (1, 0.3)], color="series3", width=1.4)
    a.path([(0, 0), E], color="series1", width=1.2)
    a.path([(1, 0), E], color="series1", width=1.2)
    a.point((0, 0), "p", pos="left", r=1.7)
    a.point((1, 0), "p", pos="right", r=1.7)
    a.point(0.2 * U, "p_1", pos="below right", r=1.7)
    a.point(E, "c(t_0)", pos="above right", r=1.7)
    a.label((0.12, 0.3), "c", pos="above", color="series3", size="footnotesize", gap=3)
    p = Plot(b, (0.2, 0.8), (0.05, 0.26), xlabel="t", W=3.0, H=2.1, xticks=[(0.5, r"t_0=\tfrac12")], yticks=[(0.17, "0.17")])
    p.path([(0.5, 0.05), (0.5, 0.17)], color="muted", width=0.4, dash="dashed")
    p.f(lambda t: z(t, 0.2), 0.2, 0.64, color="series2", width=1.0)
    p.f(lambda t: z(t, 0.1), 0.2, 0.57, color="series1", width=1.0)
    p.path([(t, y(t)) for t in (*np.linspace(0.2, 0.5, 31), *np.linspace(0.51, 0.8, 30))], color="ink", width=1.7)
    p.label((0.66, y(0.66)), "y", pos="below left", gap=2)
    p.label((0.64, z(0.64, 0.2)), r"\delta=0.2", pos="right", color="series2", gap=3)
    p.label((0.57, z(0.57, 0.1)), r"\delta=0.1", pos="right", color="series1", gap=5)
