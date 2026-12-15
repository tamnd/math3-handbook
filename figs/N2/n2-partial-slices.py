"""N2, Chapter 4, fig:tot-partial-slices.

The graph z = f(x, y) of f(x, y) = 1.8 - x^2/2 - 0.4 y^2 over the square [-1, 1]^2, drawn as a net of curves. The
plane y = 0.5 cuts it in the curve z = f(x, 0.5), and the plane x = 0.6 cuts it in the curve z = f(0.6, y). The two
curves meet at the point above (0.6, 0.5), where their tangent lines have the slopes f_x = -0.6 and f_y = -0.4.

The method: the program computes the slopes with central difference quotients and checks them against the values
-x and -0.8 y of the text.
"""

import numpy as np

from mhb.figlib import figure


def f(x, y):
    return 1.8 - x * x / 2 - 0.4 * y * y


A, B = 0.6, 0.5
FA = f(A, B)
H = 1e-5
FX = (f(A + H, B) - f(A - H, B)) / (2 * H)
FY = (f(A, B + H) - f(A, B - H)) / (2 * H)
assert abs(FX + 0.6) < 1e-8 and abs(FY + 0.4) < 1e-8 and abs(FA - 1.52) < 1e-12
S = np.linspace(-1, 1, 41)
GRID = np.linspace(-1, 1, 9)
ALT = ("A view in space of a dome-shaped surface over the square from -1 to 1 in x and y, drawn as a net of thin "
       "curves. Two curves on the surface are drawn thick: one in the plane y = 0.5, running in the x direction, and "
       "one in the plane x = 0.6, running in the y direction. They cross at a marked point. At this point a short "
       "line touches each curve; the line along x falls with slope -0.6 and the line along y falls with slope -0.4.")


@figure("n2-partial-slices", size=(3.8, 2.9), view=(-58, 24), alt=ALT)
def slices(c):
    c.axes3((1.5, 1.5, 2.3))
    for g in GRID:
        c.path([(g, y, f(g, y)) for y in S], color="light", width=0.5)
        c.path([(x, g, f(x, g)) for x in S], color="light", width=0.5)
    c.path([(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0)], color="light", width=0.4, closed=True)
    c.path([(x, B, f(x, B)) for x in S], color="series1", width=1.3)
    c.path([(A, y, f(A, y)) for y in S], color="series2", width=1.3)
    c.path([(x, B, 0) for x in S], color="series1", width=0.5, dash="dashed")
    c.path([(A, y, 0) for y in S], color="series2", width=0.5, dash="dashed")
    s = 0.45
    c.segment((A - s, B, FA - s * FX), (A + s, B, FA + s * FX), color="ink", width=0.8)
    c.segment((A, B - s, FA - s * FY), (A, B + s, FA + s * FY), color="ink", width=0.8)
    c.segment((A, B, 0), (A, B, FA), color="muted", width=0.5, dash="dashed")
    c.point((A, B, FA))
    c.label((A + s, B, FA + s * FX), r"f_x = -0.6", pos="below", size="small", color="series1")
    c.label((A, B + s, FA + s * FY), r"f_y = -0.4", pos="right", size="small", color="series2")
    c.label((1, B, 0), r"y = 0.5", pos="below", size="small", color="series1")
    c.label((A, 1, 0), r"x = 0.6", pos="right", size="small", color="series2")
