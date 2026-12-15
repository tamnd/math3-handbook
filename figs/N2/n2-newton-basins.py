"""N2, Chapter 8, fig:inv-newton-basins.

The basins of Newton's method for the system x^3 - 3xy^2 = 1, 3x^2y - y^3 = 0, which says z^3 = 1 for z = x + iy,
on the square [-2, 2]^2. Each point gets the colour of the root (1, 0), (-1/2, sqrt(3)/2) or (-1/2, -sqrt(3)/2)
that Newton's method reaches from it. Near each root its basin is a large region, but the three basins meet along
a boundary of endless detail: every point of the boundary touches all three basins.

The method: the program runs the Newton step z - (z^3 - 1)/(3z^2), as the Go package examples/N2/basins does, on a
200 by 200 grid, checks that every grid point reaches a root within 60 steps, and checks the symmetry of the picture
under the rotation by 120 degrees. The picture fills the square with the colour of the first basin and draws the
other two basins as rectangles, one for each run of equal cells, each a little larger than its cells so that no seams show.
"""

import numpy as np

from mhb.figlib import figure

ROOTS = np.array([1, complex(-0.5, np.sqrt(3) / 2), complex(-0.5, -np.sqrt(3) / 2)])
N = 200
xs = -2 + (np.arange(N) + 0.5) * 4 / N
Z = xs[None, :] + 1j * xs[:, None]
z = Z.copy()
for _ in range(60):
    z = z - (z ** 3 - 1) / (3 * z ** 2)
dist = np.abs(z[..., None] - ROOTS[None, None, :])
BASIN = np.argmin(dist, axis=2)
assert np.all(dist.min(axis=2) < 1e-9)
# Rotation by 120 degrees: the point w z has the basin of z plus 1 (checked at a few grid-free points).
w = ROOTS[1]
for p in (complex(-0.7, 0.3), complex(0.2, 1.4), complex(-1.3, -0.4), complex(0.5, 0.5)):
    q, r = p, p * w
    for _ in range(80):
        q, r = q - (q ** 3 - 1) / (3 * q ** 2), r - (r ** 3 - 1) / (3 * r ** 2)
    assert (np.argmin(abs(r - ROOTS))) == (np.argmin(abs(q - ROOTS)) + 1) % 3



def rectangles(b):
    """The cells of basin b as rectangles (i0, i1, j0, j1) of grid indices: runs along each row, merged with the
    same run in the rows above."""
    done, open_ = [], {}
    for j in range(N):
        row, i, cur = BASIN[j], 0, {}
        while i < N:
            k = i
            while k + 1 < N and row[k + 1] == row[i]:
                k += 1
            if row[i] == b:
                cur[(i, k)] = open_.pop((i, k), j)
            i = k + 1
        done += [(i, k, j0, j - 1) for (i, k), j0 in open_.items()]
        open_ = cur
    return done + [(i, k, j0, N - 1) for (i, k), j0 in open_.items()]


RECTS = {b: rectangles(b) for b in (1, 2)}
cells = sum((k - i + 1) * (j1 - j0 + 1) for b in (1, 2) for i, k, j0, j1 in RECTS[b])
assert cells == np.count_nonzero(BASIN != 0)

ALT = ("A square picture in three colours. Around each of the three cube roots of 1 lies a large region of one "
       "colour. Between them, along three rays from the origin, run chains of smaller and smaller blobs of all "
       "three colours, so that the colours meet everywhere along the boundaries.")
H = 4 / N


@figure("n2-newton-basins", size=(3.0, 3.0), alt=ALT)
def newton_basins(a):
    a.view(-2, 2, -2, 2)
    cols = ("series1", "series2", "series3")
    a.region([(-2, -2), (2, -2), (2, 2), (-2, 2)], color=cols[0], k=0.55)
    for b in (1, 2):
        for i, k, j0, j1 in RECTS[b]:
            x0, x1, y0, y1 = -2 + i * H, -2 + (k + 1.3) * H, -2 + j0 * H, -2 + (j1 + 1.3) * H
            a.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=cols[b], k=0.55)
    a.axes(-2, 2, -2, 2, xticks=(-1, 1), yticks=(-1, 1))
    for r in ROOTS:
        a.point((r.real, r.imag))
