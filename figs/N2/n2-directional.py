"""N2, Chapter 4, fig:tot-directional.

The graph of f(x, y) = 1.8 - x^2/2 - 0.4 y^2 over [-1, 1]^2, cut by the vertical plane through a = (-0.5, -0.4) in
the direction of the unit vector u = (0.8, 0.6). The cut curve t -> f(a + t u), its tangent line at t = 0, and the
vector u drawn at a in the plane z = 0.

The method: the program computes the slope of the cut curve at t = 0 with a central difference quotient and checks
that it is grad f(a) . u = 0.592, the value of the text. It checks that the line a + t u stays in the square for the
range of t that it draws.
"""

import numpy as np

from mhb.figlib import figure


def f(x, y):
    return 1.8 - x * x / 2 - 0.4 * y * y


A = np.array([-0.5, -0.4])
U = np.array([0.8, 0.6])
FA = f(*A)
H = 1e-5
SLOPE = (f(*(A + H * U)) - f(*(A - H * U))) / (2 * H)
assert abs(np.linalg.norm(U) - 1) < 1e-12 and abs(SLOPE - 0.592) < 1e-8
T = np.linspace(-0.6, 1.6, 45)
LINE = [A + t * U for t in T]
assert all(abs(p[0]) <= 1 and abs(p[1]) <= 1 for p in LINE)
S = np.linspace(-1, 1, 41)
GRID = np.linspace(-1, 1, 9)
ALT = ("A view in space of the dome-shaped surface of the previous figure, drawn as a net of thin curves. A vertical "
       "shaded plane stands on a line through the point a in the floor, in the direction of a short arrow u. The "
       "plane cuts the surface in a thick curve that rises and then falls. At the point above a, a straight line "
       "touches the curve and rises with slope 0.592.")


@figure("n2-directional", size=(3.8, 2.9), view=(-58, 24), alt=ALT)
def directional(c):
    c.axes3((1.5, 1.5, 2.3))
    for g in GRID:
        c.path([(g, y, f(g, y)) for y in S], color="light", width=0.5)
        c.path([(x, g, f(x, g)) for x in S], color="light", width=0.5)
    c.path([(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0)], color="light", width=0.4, closed=True)
    p0, p1 = LINE[0], LINE[-1]
    c.polygon3([(p0[0], p0[1], 0), (p1[0], p1[1], 0), (p1[0], p1[1], 2.0), (p0[0], p0[1], 2.0)], k=0.85,
               opacity=0.5, edge="muted")
    c.path([(p[0], p[1], f(*p)) for p in LINE], color="accent", width=1.3)
    s = 0.5
    q0, q1 = A - s * U, A + s * U
    c.segment((q0[0], q0[1], FA - s * SLOPE), (q1[0], q1[1], FA + s * SLOPE), color="ink", width=0.8)
    c.segment((A[0], A[1], 0), (A[0], A[1], FA), color="muted", width=0.5, dash="dashed")
    c.arrow((A[0], A[1], 0), (A[0] + 0.5 * U[0], A[1] + 0.5 * U[1], 0), color="ink", width=0.9)
    c.label((A[0] + 0.5 * U[0], A[1] + 0.5 * U[1], 0), r"\mathbf{u}", pos="below right", size="small")
    c.point((A[0], A[1], 0), r"\mathbf{a}", pos="below left", size="small")
    c.point((A[0], A[1], FA))
    c.label((q1[0], q1[1], FA + s * SLOPE), r"\text{slope } 0.592", pos="above left", size="small", gap=10)
