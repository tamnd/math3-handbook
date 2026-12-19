"""N2, Chapter 6, fig:hder-taylor-segment.

Taylor's formula along a segment for f(x, y) = e^x cos y, a = (0, 0) and h = (1, 0.8). Panel (a) shows level
curves of f and the segment from a to a + h. Panel (b) shows phi(t) = f(a + t h) on [0, 1] and its Taylor polynomial
of order two, 1 + t + 0.18 t^2.

The method: the level curve f = c is the graph y = arccos(c e^(-x)) and its mirror image, for x >= ln c. The program
checks that f is c on these curves, and computes phi(0), phi'(0) and phi''(0) with differences; it checks that they
are 1, 1 and h^T H h = 1 - 0.64 = 0.36.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

HX, HY = 1.0, 0.8
f = lambda x, y: math.exp(x) * math.cos(y)
phi = lambda t: f(t * HX, t * HY)
T2 = lambda t: 1 + t + 0.18 * t * t
LEVELS = (0.5, 1.0, 1.5, 2.0, 2.5)
X0, X1, Y0, Y1 = -0.6, 1.5, -1.0, 1.2


def level(cval):
    xs = np.linspace(max(math.log(cval), X0) + 1e-9, X1, 120)
    return [(x, math.acos(min(1.0, cval * math.exp(-x)))) for x in xs]


for cval in LEVELS:
    for x, y in level(cval)[::20]:
        assert abs(f(x, y) - cval) < 1e-9
d = 1e-4
assert abs(phi(0) - 1) < 1e-12
assert abs((phi(d) - phi(-d)) / (2 * d) - 1) < 1e-7
assert abs((phi(d) - 2 * phi(0) + phi(-d)) / d ** 2 - (HX ** 2 - HY ** 2)) < 1e-5
assert abs(HX ** 2 - HY ** 2 - 0.36) < 1e-12

ALT = ("Left: level curves of e^x cos y, which open to the right like nested arcs symmetric about the x-axis, "
       "and a straight segment from the origin a to the point a + h = (1, 0.8). Right: on the interval from 0 to 1, "
       "the graph of phi rises from 1 to about 1.89, and the dashed parabola 1 + t + 0.18 t^2 starts with it and "
       "rises above it, to 2.18 at t = 1.")


@figure("n2-taylor-segment", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def taylor_segment(a, b):
    a.view(X0, X1 + 0.1, Y0, Y1 + 0.1)
    a.axes(X0, X1, Y0, Y1, xticks=(1,), yticks=(1,), xticklabels=("",), yticklabels=("",), zero="")
    a.label((1, 0), "1", pos="below right", size="footnotesize", gap=2.6)
    a.label((0, 1), "1", pos="right", size="footnotesize", gap=2.6)
    for cval in LEVELS:
        pts = [(x, y) for x, y in level(cval) if y <= Y1 and -y >= Y0]
        lower = [(x, -y) for x, y in reversed(pts)]
        if math.log(cval) > X0:
            a.path(lower + pts, color="muted", width=0.5, smooth=True)
        else:
            a.path(lower, color="muted", width=0.5, smooth=True)
            a.path(pts, color="muted", width=0.5, smooth=True)
    a.segment((0, 0), (HX, HY), color="accent", width=1.2)
    a.point((0, 0), r"\mathbf{a}", pos="below left")
    a.point((HX, HY))
    a.label((HX, HY), r"\mathbf{a} + \mathbf{h}", pos="above left", gap=3.5, halo=True)
    a.caption = "level curves and the segment"
    b.axes(0, 1.1, 0, 2.4, xlabel="t", ylabel="", xticks=(1,), yticks=(1, 2))
    b.function(phi, 0, 1, color="ink", width=1.0)
    b.function(T2, 0, 1, color="accent", width=1.0, dash="dashed")
    b.label((1, phi(1)), r"\varphi", pos="right")
    b.label((1, T2(1)), "1 + t + 0.18t^2", pos="above", color="accent", size="footnotesize")
    b.caption = r"$\varphi$ and its Taylor polynomial"
