"""N2, Chapter 4, fig:tot-tangent-plane.

The graph of f(x, y) = 1.8 - x^2/2 - 0.4 y^2 over [-1, 1]^2, drawn as a net of curves, and a patch of its tangent
plane z = 1.62 - 0.4 (x - 0.4) + 0.4 (y + 0.5) at the point above (0.4, -0.5), over the square of side 1 with this
centre.

The method: the program computes f and its partial derivatives at (0.4, -0.5) and checks the values 1.62, -0.4 and
0.4 of the text. It checks that the vertical gap between the graph and the plane is (x - 0.4)^2/2 + 0.4 (y + 0.5)^2,
which is small compared with the distance to the point near it and grows away from it.
"""

import numpy as np

from mhb.figlib import figure


def f(x, y):
    return 1.8 - x * x / 2 - 0.4 * y * y


A, B = 0.4, -0.5
FA = f(A, B)
H = 1e-5
FX = (f(A + H, B) - f(A - H, B)) / (2 * H)
FY = (f(A, B + H) - f(A, B - H)) / (2 * H)
assert abs(FA - 1.62) < 1e-12 and abs(FX + 0.4) < 1e-8 and abs(FY - 0.4) < 1e-8


def plane(x, y):
    return FA + FX * (x - A) + FY * (y - B)


for x, y in ((0.5, -0.4), (0.9, 0.0), (-0.1, -1.0)):
    gap = plane(x, y) - f(x, y)
    assert abs(gap - ((x - A) ** 2 / 2 + 0.4 * (y - B) ** 2)) < 1e-6
S = np.linspace(-1, 1, 41)
GRID = np.linspace(-1, 1, 9)
W = 0.5
ALT = ("A view in space of a dome-shaped surface over the square from -1 to 1 in x and y, drawn as a net of thin "
       "curves. A flat shaded square patch of a plane touches the surface at one marked point, at the front right of "
       "the dome. Near the point the patch lies on the surface; toward its edges it rises above the surface.")


@figure("n2-tangent-plane", size=(3.8, 2.9), view=(-58, 24), alt=ALT)
def tangent(c):
    c.axes3((1.5, 1.5, 2.4))
    for g in GRID:
        c.path([(g, y, f(g, y)) for y in S], color="muted", width=0.5)
        c.path([(x, g, f(x, g)) for x in S], color="muted", width=0.5)
    c.path([(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0)], color="light", width=0.4, closed=True)
    corners = [(A - W, B - W), (A + W, B - W), (A + W, B + W), (A - W, B + W)]
    c.polygon3([(x, y, plane(x, y)) for x, y in corners], k=0.7, opacity=0.6, edge="accent")
    c.segment((A, B, 0), (A, B, FA), color="muted", width=0.5, dash="dashed")
    c.point((A, B, 0), r"(0.4, -0.5)", pos="below", size="small")
    c.point((A, B, FA), color="accent")
