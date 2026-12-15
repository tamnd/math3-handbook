"""N2, Chapter 7, fig:ext-least-squares-plane.

The nine data points (x, y, z) of the chapter's example, with x and y in {0, 1, 2}, and their least squares plane
z = 2/3 + 3x/2 + 3y/2. Each point is joined to the plane by a vertical segment, its residual. Full dots lie above
the plane and hollow dots below. Heights are scaled by 0.5.

The method: the program solves the normal equations A^T A c = A^T z with numpy, checks the solution
(2/3, 3/2, 3/2) against numpy's least squares routine, and checks that the residuals are 1/3 at the corners, -1/6 at
the midpoints of the sides and -2/3 at the centre, with the sum of squares 1.
"""

import numpy as np

from mhb.figlib import figure

Z = {(0, 0): 1, (1, 0): 2, (2, 0): 4, (0, 1): 2, (1, 1): 3, (2, 1): 5, (0, 2): 4, (1, 2): 5, (2, 2): 7}
pts = sorted(Z)
A = np.array([[1, x, y] for x, y in pts], dtype=float)
b = np.array([Z[p] for p in pts], dtype=float)
coef = np.linalg.solve(A.T @ A, A.T @ b)
assert np.allclose(coef, [2 / 3, 1.5, 1.5])
assert np.allclose(coef, np.linalg.lstsq(A, b, rcond=None)[0])
plane = lambda x, y: coef[0] + coef[1] * x + coef[2] * y
res = {p: Z[p] - plane(*p) for p in pts}
for (x, y), r in res.items():
    kind = (x == 1) + (y == 1)
    assert abs(r - (1 / 3, -1 / 6, -2 / 3)[kind]) < 1e-12
assert abs(sum(r * r for r in res.values()) - 1) < 1e-12

ALT = ("A tilted plane over a square grid, rising from the near corner to the far corner, and nine dots near it, "
       "one over each point of a three by three grid. A short vertical segment joins each dot to the plane. The four "
       "corner dots lie a little above the plane, and the other five a little below.")

S = 0.5
G = np.linspace(-0.25, 2.25, 6)


@figure("n2-least-squares-plane", size=(3.6, 2.8), view=(-70, 12), alt=ALT)
def least_squares_plane(a):
    a.axes3((2.8, 2.8, 2.9))
    for i in range(5):
        for j in range(5):
            quad = [(G[i], G[j]), (G[i + 1], G[j]), (G[i + 1], G[j + 1]), (G[i], G[j + 1])]
            a.polygon3([(x, y, S * plane(x, y)) for x, y in quad], fill="accent", k=0.3, opacity=0.65, width=0.3)
    for (x, y) in pts:
        z, zp = S * Z[(x, y)], S * plane(x, y)
        a.segment3((x, y, zp), (x, y, z), color="ink", width=0.8)
        a.point((x, y, z), hollow=res[(x, y)] < 0)
