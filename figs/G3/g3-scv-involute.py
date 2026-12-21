"""G3, Chapter 1, fig:scv-involute.

Left: the involute of the unit circle, beta(s) + (c - s) T(s) with c = 0 and beta(s) = (cos s, sin s), for
0 <= s <= 2 pi, drawn as the path of the end of a string unwound from the circle; five positions of the string are
drawn. Right: the parabola y = x^2/2 and its evolute (-t^3, 1 + 3t^2/2), a semicubical parabola with its cusp at the
centre of curvature (0, 1) of the vertex, with normal lines of the parabola, each tangent to the evolute.

The method: the program checks that each string is tangent to the circle and has the length of the unwound arc, that
the involute meets each string at a right angle, and that each normal line of the parabola touches the evolute at
the centre of curvature.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def circ(s):
    return np.array([math.cos(s), math.sin(s)])


def tan(s):
    return np.array([-math.sin(s), math.cos(s)])


def inv(s):
    return circ(s) - s * tan(s)


STRINGS = (1.0, 2.2, 3.4, 4.6, 5.8)
for s in STRINGS:
    assert abs(np.linalg.norm(inv(s) - circ(s)) - s) < 1e-12
    h = 1e-6
    v = (inv(s + h) - inv(s - h)) / (2 * h)
    assert abs(v @ tan(s)) < 1e-6


def ev(t):
    return np.array([-t ** 3, 1 + 1.5 * t * t])


NORMALS = (-1.0, -0.6, -0.3, 0.3, 0.6, 1.0)
for t in NORMALS:
    p = np.array([t, t * t / 2])
    n = np.array([-t, 1.0]) / math.hypot(1, t)
    kap = 1 / (1 + t * t) ** 1.5
    assert np.allclose(p + n / kap, ev(t))
    h = 1e-6
    e1 = (ev(t + h) - ev(t - h)) / (2 * h)
    assert abs(e1[0] * n[1] - e1[1] * n[0]) < 1e-5     # the evolute is tangent to the normal line
ALT = ("Two panels. Left: a unit circle with a spiral that starts on it and winds outward; five straight strings "
       "leave the circle along tangents and end on the spiral. Right: an upward parabola with several of its "
       "normal lines; the lines touch a curve with a sharp point above the vertex of the parabola, its evolute.")


@figure("g3-scv-involute", size=(FULL, 2.6), panels=2, share=False, ratios=(1.15, 1), alt=ALT)
def involute(a, b):
    a.circle((0, 0), 1.0, color="ink", width=1.0)
    a.path([inv(s) for s in np.linspace(0, 2 * math.pi, 300)], color="accent", width=1.2)
    for s in STRINGS:
        a.segment(circ(s), inv(s), color="muted", width=0.6)
        a.point(circ(s), r=1.1)
    a.point(circ(0), r=1.4)
    a.label(inv(6.1), r"\text{involute}", pos="below left", math=True, size="footnotesize")
    xs = np.linspace(-1.9, 1.9, 200)
    b.path([(x, x * x / 2) for x in xs], color="ink", width=1.1)
    b.path([ev(t) for t in np.linspace(-1.15, 1.15, 200)], color="accent", width=1.2)
    for t in NORMALS:
        p = np.array([t, t * t / 2])
        e = ev(t)
        u = (e - p) / np.linalg.norm(e - p)
        b.segment(p - 0.25 * u, e + 0.5 * u, color="muted", width=0.5)
        b.point(e, r=1.0, color="accent")
    b.point((0, 1), "(0, 1)", pos="below", halo=True)
    b.label((1.9, 1.805), r"y = x^2/2", pos="right", size="footnotesize")
    b.label(ev(1.15), r"\text{evolute}", pos="above", size="footnotesize")
