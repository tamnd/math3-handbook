"""G9, Chapter 4, fig:oint-thom-form. The dual form of a curve S in a surface M.

(a) The tube of a closed curve S in the plane with its fibres. The shade shows the size of the form: it is largest near S and 0
at the edge of the tube. (b) The bump along one fibre, rho(s) = C exp(-1 / (1 - s^2)) for |s| < 1, with integral 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

TAU = 2 * math.pi


def s_curve(t):
    r = 1 + 0.17 * math.cos(2 * t + 0.5) + 0.07 * math.cos(3 * t)
    return np.array([1.15 * r * math.cos(t), 0.86 * r * math.sin(t)])


def normal(t):
    d = s_curve(t + 1e-5) - s_curve(t - 1e-5)
    d /= np.linalg.norm(d)
    return np.array([d[1], -d[0]])      # det(normal, tangent) > 0


def bump(s):
    return math.exp(-1 / (1 - s * s)) if abs(s) < 1 else 0.0


X = np.linspace(-1, 1, 20001)
TOTAL = sum(bump(s) for s in X) * 1e-4
assert abs(TOTAL - 0.443994) < 1e-6
C0 = 1 / TOTAL
for t in np.linspace(0, TAU, 50):
    d = s_curve(t + 1e-5) - s_curve(t - 1e-5)
    assert np.linalg.det([normal(t), d]) > 0
WIDTH = 0.26
T = np.linspace(0, TAU, 145)
KAPPA = []
for t in T:
    p, q, r = s_curve(t - 1e-3), s_curve(t), s_curve(t + 1e-3)
    d1, d2 = (r - p) / 2e-3, (r - 2 * q + p) / 1e-6
    KAPPA.append(abs(d1[0] * d2[1] - d1[1] * d2[0]) / np.linalg.norm(d1) ** 3)
assert max(KAPPA) * WIDTH < 1           # the fibres do not meet near S

ALT = ("Two panels. On the left, a closed curve S with a shaded band around it, dark near the curve and light at the edges, "
       "and short segments across the band. One of them is marked as a fibre. On the right, the graph of a bump over the "
       "interval from minus c to c, marked rho, with the area 1 under it.")


@figure("g9-oint-thom-form", size=(FULL * 0.95, 2.1), panels=2, share=False, alt=ALT)
def thom(a, b):
    a.view(-1.85, 1.95, -1.4, 1.4)
    levels = 7
    for j in range(levels, 0, -1):
        w = WIDTH * j / levels
        k = 0.95 - 0.62 * bump((j - 0.5) / levels) / bump(0)
        ring = [s_curve(t) + w * normal(t) for t in T] + [s_curve(t) - w * normal(t) for t in T[::-1]]
        a.polygon(ring, fill=tint("series1", k), color=tint("series1", k), width=0.2)
    for t in np.linspace(0, TAU, 37)[:-1]:
        a.segment(s_curve(t) - WIDTH * normal(t), s_curve(t) + WIDTH * normal(t), color="muted", width=0.35)
    a.path([s_curve(t) for t in T], color="series2", width=1.5)
    t0 = 0.35
    a.segment(s_curve(t0) - WIDTH * normal(t0), s_curve(t0) + WIDTH * normal(t0), color="ink", width=1.4)
    a.point(s_curve(t0), color="ink", r=1.8)
    a.label(s_curve(t0) + WIDTH * normal(t0), "D_z", pos="right", gap=3)
    a.label(s_curve(math.pi) + WIDTH * normal(math.pi), "S", pos="left", color="series2", gap=4)

    xs = np.linspace(-1, 1, 161)
    b.view(-1.6, 1.6, -0.35, 1.1)
    b.region([(1.15 * x, C0 * bump(x)) for x in xs], color="series1", k=0.78)
    b.segment((-1.55, 0), (1.55, 0), color="muted", width=0.7)
    b.path([(-1.55, 0)] + [(1.15 * x, C0 * bump(x)) for x in xs] + [(1.55, 0)], color="series1", width=1.4)
    b.point((0, 0), color="series2", r=1.9)
    b.label((0, 0), "0", pos="below", gap=5)
    b.label((1.15 * 0.5, C0 * bump(0.5)), "\\rho", pos="above right", color="series1", gap=4)
    for x, name in ((-1.15, "-c"), (1.15, "c")):
        b.segment((x, -0.03), (x, 0.03), color="ink", width=0.7)
        b.label((x, 0), name, pos="below", gap=5)
    b.label((0, 0.36), "1", pos="center")
