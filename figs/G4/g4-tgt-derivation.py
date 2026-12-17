"""G4, Chapter 2, fig:tgt-derivation.

Two panels. (a) The graph of f(x, y) = 1 + x^2/2 - y^2/3 + xy/4 over the square [-1, 1.5]^2, the line through
a = (0.5, 0.5) in the direction v = (1, 0.6) in the plane z = 0, the curve of the graph above that line, and its
tangent line at a. (b) The function g(t) = f(a + t v) for -1 <= t <= 1 with its tangent line at t = 0, of slope
D_v f(a) = 0.5.

The program checks the gradient (0.625, -5/24) at a, the slope 0.5 by central differences, and f(a) = 53/48.
"""

import math

import numpy as np

from g4kit import Scene, grid
from mhb.figlib import FULL, figure


def f(x, y):
    return 1 + x * x / 2 - y * y / 3 + x * y / 4


A = np.array([0.5, 0.5])
V = np.array([1.0, 0.6])
FA = f(*A)
SLOPE = 0.625 * V[0] - 5 / 24 * V[1]
assert abs(FA - 53 / 48) < 1e-12
assert abs(SLOPE - 0.5) < 1e-12
h = 1e-6
assert abs((f(*(A + h * V)) - f(*(A - h * V))) / (2 * h) - SLOPE) < 1e-8
assert abs((f(A[0] + h, A[1]) - f(A[0] - h, A[1])) / (2 * h) - 0.625) < 1e-8
assert abs((f(A[0], A[1] + h) - f(A[0], A[1] - h)) / (2 * h) + 5 / 24) < 1e-8

G = grid(lambda x, y: (x, y, f(x, y)), -1, 1.5, -1, 1.5, 20, 20)
T0, T1 = -1.4, 1.0
ALT = ("Two panels. On the left, a curved surface over a square in the floor plane. A straight line in the floor "
       "passes through a marked point a, the curve of the surface above it is drawn, and a straight tangent line "
       "touches the curve above a. On the right, a graph of one variable t with a curve and its tangent line at "
       "t equal to 0, whose slope is one half.")


@figure("g4-tgt-derivation", size=(FULL, 2.4), panels=2, view=(-60, 24), share=False, ratios=(1.25, 1), alt=ALT)
def derivation(a, b):
    s = Scene(a)
    floor = [(-1, -1, 0), (1.5, -1, 0), (1.5, 1.5, 0), (-1, 1.5, 0)]
    for i in range(4):
        s.curve([floor[i], floor[(i + 1) % 4]], color="muted", width=0.5, bias=-1)
    ts = np.linspace(T0, T1, 60)
    s.curve([(*(A + t * V), 0) for t in ts], color="series2", width=0.8, bias=-1)
    for t in (T0, 0, T1):
        q = A + t * V
        s.curve([(*q, 0), (*q, f(*q))], color="muted", width=0.4, dash="dashed", bias=-1)
    s.surface(G, color="series4", edge="series4", width=0.05, k=(0.3, 0.8), opacity=0.85)
    s.curve([(*(A + t * V), f(*(A + t * V))) for t in ts], color="series1", width=1.0, bias=0.2)
    s.curve([(*(A + t * V), FA + t * SLOPE) for t in (-0.8, 0.8)], color="ink", width=0.8, bias=0.3)
    s.dot((*A, FA), r=0.04, bias=0.4)
    s.dot((*A, 0), r=0.04, bias=-0.5)
    s.draw()
    a.label((*A, 0), r"\mathbf{a}", pos="below")
    a.label((*(A + T1 * V), 0), r"\mathbf{a} + t\mathbf{v}", pos="right", color="series2", size="footnotesize")
    b.axes(-1.5, 1.2, 0, 1.8, xlabel="t", ylabel="", xticks=(-1, 1), yticks=(1,))
    b.function(lambda t: f(*(A + t * V)), T0, T1, color="series1", width=1.0)
    b.segment((-0.9, FA - 0.9 * SLOPE), (0.9, FA + 0.9 * SLOPE), color="ink", width=0.8)
    b.point((0, FA))
    b.label((0.9, FA + 0.9 * SLOPE), r"\text{slope } D_{\mathbf{v}} f(\mathbf{a}) = 0.5", pos="above left",
            size="footnotesize")
    b.label((T1, f(*(A + T1 * V))), r"f(\mathbf{a} + t\mathbf{v})", pos="right", color="series1", size="footnotesize")
