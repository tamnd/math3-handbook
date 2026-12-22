"""N12, Chapter 6, fig:qfrm-dirichlet-square. The first six Dirichlet eigenfunctions of the unit square.

The eigenfunction sin(j pi x) sin(k pi y) has a constant sign on each rectangle of the grid of steps 1/j and 1/k,
with the sign (-1)^(a + b) on the rectangle (a, b). The program shades these rectangles, draws the nodal lines,
and checks by finite differences on a grid that -Delta u = pi^2 (j^2 + k^2) u and that the signs are right.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

MODES = [(1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (3, 1)]
NAMES = {2: r"2\pi^2", 5: r"5\pi^2", 8: r"8\pi^2", 10: r"10\pi^2"}

# Check -Delta u = lambda u by the 5-point difference quotient, and the sign pattern.
n = 400
g = np.linspace(0, 1, n + 1)
X, Y = np.meshgrid(g, g, indexing="ij")
hh = g[1] - g[0]
for j, k in MODES:
    u = np.sin(j * math.pi * X) * np.sin(k * math.pi * Y)
    lap = (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4 * u[1:-1, 1:-1]) / hh ** 2
    lam = math.pi ** 2 * (j * j + k * k)
    assert np.max(np.abs(-lap - lam * u[1:-1, 1:-1])) < 1e-3 * lam
    for a in range(j):
        for b in range(k):
            cx, cy = (a + 0.5) / j, (b + 0.5) / k
            s = math.sin(j * math.pi * cx) * math.sin(k * math.pi * cy)
            assert s * (-1) ** (a + b) > 0.99
assert [j * j + k * k for j, k in MODES] == [2, 5, 5, 8, 10, 10]

ALT = ("Six unit squares in two rows of three. Each is cut by vertical and horizontal nodal lines into a "
       "checkerboard of rectangles shaded in two colours for the sign of the eigenfunction: one piece for (1, 1), "
       "two pieces one above the other for (1, 2), two side by side for (2, 1), four for (2, 2), three horizontal "
       "strips for (1, 3) and three vertical strips for (3, 1). The eigenvalues under the squares are 2 pi squared, "
       "5 pi squared twice, 8 pi squared and 10 pi squared twice.")


@figure("n12-qfrm-dirichlet-square", size=(FULL * 0.8, 3.3), panels=6, cols=3, aspect="equal", share=False,
        alt=ALT)
def dirichlet_square(*cs):
    for c, (j, k) in zip(cs, MODES):
        for a in range(j):
            for b in range(k):
                x0, x1, y0, y1 = a / j, (a + 1) / j, b / k, (b + 1) / k
                col = "series1" if (a + b) % 2 == 0 else "series2"
                c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=col, k=0.55)
        for a in range(1, j):
            c.segment((a / j, 0), (a / j, 1), color="ink", width=0.9)
        for b in range(1, k):
            c.segment((0, b / k), (1, b / k), color="ink", width=0.9)
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.6)
        c.caption = "$(%d, %d)$: $%s$" % (j, k, NAMES[j * j + k * k])
