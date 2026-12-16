"""G3, Chapter 5, fig:gmap-normal-sections.

Left: the saddle z = (x^2 - y^2)/2 near 0, where N = (0, 0, 1), the principal curvatures are k1 = 1 and k2 = -1, and
the principal directions are the x and y axes. On it, the normal sections in the directions at the angles theta = 0,
30, 45, 60 and 90 degrees from the x axis: the curves t -> (t cos theta, t sin theta, cos(2 theta) t^2 / 2). Right:
the same curves drawn in their own planes, as graphs z = k_n t^2 / 2 with k_n = cos(2 theta), the value of Euler's
formula.

The method: the program checks that each curve lies on the saddle and in the plane spanned by N and the direction
(cos theta, sin theta, 0), and that its curvature at t = 0, from central differences, is |cos 2 theta|.
"""

import math

import numpy as np

from g3kit import Scene, derivs, frame_of, grid
from mhb.figlib import FULL, figure

ANG = [0, 30, 45, 60, 90]
COL = ["series1", "series2", "ink", "series3", "series4"]
R = 1.1
VIEW = (-35, 25)


def saddle(x, y):
    return np.array([x, y, (x * x - y * y) / 2])


def section(th):
    c, s = math.cos(math.radians(th)), math.sin(math.radians(th))
    return lambda t: np.array([t * c, t * s, math.cos(math.radians(2 * th)) * t * t / 2])


for th in ANG:
    g = section(th)
    for t in np.linspace(-1, 1, 9):
        p = g(t)
        assert abs(p[2] - (p[0] ** 2 - p[1] ** 2) / 2) < 1e-12
        n = np.array([-math.sin(math.radians(th)), math.cos(math.radians(th)), 0])
        assert abs(p @ n) < 1e-12
    d1, d2, d3 = derivs(g, 0.0)
    k = np.linalg.norm(np.cross(d1, d2)) / np.linalg.norm(d1) ** 3
    assert abs(k - abs(math.cos(math.radians(2 * th)))) < 1e-6
ALT = ("Two panels. Left: a saddle surface with five curves through its centre, each cut by a vertical plane in a "
       "different direction: one bends up, one is straight, one bends down, and two lie between. Right: the same five "
       "curves drawn flat as parabolas through the origin, from the one that opens upward most to the one that opens "
       "downward, with the straight one in the middle.")


@figure("g3-gmap-normal-sections", size=(FULL, 2.4), panels=2, ratios=(1.2, 0.8), share=False, view=VIEW, alt=ALT)
def sections(a, b):
    s = Scene(a)
    P = grid(lambda r, t: saddle(r * math.cos(t), r * math.sin(t)), 0.0, R, 0, 2 * math.pi, 10, 48)
    s.surface(P, color="muted", edge="muted", width=0.03, k=(0.45, 0.92))
    for th, col in zip(ANG, COL):
        g = section(th)
        s.curve([g(t) for t in np.linspace(-R, R, 81)], color=col, width=1.0, bias=0.08)
    s.arrow((0, 0, 0), (0, 0, 0.7), bias=3, color="ink", width=0.8)
    s.draw()
    a.label((0, 0, 0.7), r"\mathbf{N}", pos="above")
    a.label(section(0)(R), r"\theta = 0^\circ", pos="right", size="footnotesize")
    a.label(section(90)(R), r"90^\circ", pos="below", size="footnotesize")
    b.axes(-1.25, 1.6, -0.75, 0.75, xlabel="t", ylabel="z", xticks=(), yticks=(), zero="")
    for th, col in zip(ANG, COL):
        k = math.cos(math.radians(2 * th))
        b.path([(t, k * t * t / 2) for t in np.linspace(-1.2, 1.2, 81)], color=col, width=1.0)
        pos = "above" if th == 45 else "right"
        b.label((1.2, k * 0.72), f"{th}^\\circ", pos=pos, size="footnotesize")
