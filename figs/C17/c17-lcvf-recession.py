"""C17, Chapter 2, fig:lcvf-recession. The recession function of (1 + x^2)^(1/2) is |u|.

The graph of f(x) = (1 + x^2)^(1/2), and the cone (0, 1) + epi f_infinity = {(x, y) : y >= 1 + |x|}, with
f_infinity(u) = |u|. The cone lies in epi f, since 1 + |x| >= (1 + x^2)^(1/2). Its edges are parallel to the
asymptotes y = x and y = -x. The program checks the inclusion, the limit (f(t u) - f(0)) / t -> |u|, and that
f(x) - |x| tends to 0.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def f(x):
    return math.sqrt(1 + x * x)


for x in np.linspace(-50, 50, 10001):
    assert 1 + abs(x) >= f(x) - 1e-12
for u in (-2.0, -0.5, 1.0, 3.0):
    assert abs((f(1e7 * u) - f(0)) / 1e7 - abs(u)) < 1e-6
assert f(1e4) - 1e4 < 1e-4

X, Y = 3.0, 3.6
ALT = ("A curve shaped like a wide U with its lowest point at height 1 on the vertical axis, the region above it "
       "lightly shaded, two dashed lines y = x and y = -x that the curve approaches, and a darker shaded wedge with "
       "its tip at (0, 1) and edges parallel to the dashed lines, inside the region above the curve.")


@figure("c17-lcvf-recession", size=(WIDE, 2.3), panels=1, aspect="auto", alt=ALT)
def recession(p):
    p.view(-Y - 0.15, Y + 0.25, -0.5, Y + 0.4)
    graph = [(x, f(x)) for x in np.linspace(-math.sqrt(Y * Y - 1), math.sqrt(Y * Y - 1), 201)]
    p.region(graph, color="accent", k=0.85)
    cone = [(-(Y - 1), Y), (0, 1), (Y - 1, Y)]
    p.region(cone, color="accent", k=0.5)
    p.segment((0, 1), (Y - 1, Y), color="ink", width=0.8)
    p.segment((0, 1), (-(Y - 1), Y), color="ink", width=0.8)
    p.segment((0, 0), (Y, Y), color="muted", width=0.5, dash="dashed")
    p.segment((0, 0), (-Y, Y), color="muted", width=0.5, dash="dashed")
    p.curve(graph, color="accent")
    p.axes(-X, X, 0, Y, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[1, 2, 3], bare=("y1",))
    p.point((0, 1), r=1.6)
    p.label((0, 1), "(0, 1)", pos="below right", size="footnotesize", halo=True)
    p.label((2.7, f(2.7)), "f", pos="below right", color="accent")
    p.label((0, 2.4), r"(0,1) + \operatorname{epi} f_\infty", pos="center", size="footnotesize", halo=True)
