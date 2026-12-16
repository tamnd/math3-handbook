"""C1, Chapter 2, fig:nle-newton-basins. The basins of the three roots of z^3 = 1 for Newton's method.

The program runs z <- z - (z^3 - 1)/(3 z^2) from the centres of a 150 by 150 grid of cells over [-1.6, 1.6]^2 for 60
steps, and colours each cell by the root within 1e-8 of the end point. Runs of equal cells in a row become one
rectangle, which overlaps the next by a hair so that no seam shows. The program checks the claims of the caption: the
positive real axis goes to 1, each basin holds a third of the cells within 1 percent (the picture has the symmetry of
a rotation by 120 degrees), and the cells next to the ray of angle pi, between the basins of the two complex roots,
take all three colours.
"""

import cmath
import math

from mhb.figlib import FULL, figure, style, tint

N, R, STEPS = 150, 1.6, 60
ROOTS = [cmath.exp(2j * math.pi * k / 3) for k in range(3)]


def basin(z):
    for _ in range(STEPS):
        if z == 0:
            return -1
        z -= (z ** 3 - 1) / (3 * z * z)
    for k, r in enumerate(ROOTS):
        if abs(z - r) < 1e-8:
            return k
    return -1


H = 2 * R / N
GRID = [[basin(complex(-R + (j + 0.5) * H, -R + (i + 0.5) * H)) for j in range(N)] for i in range(N)]
assert all(basin(complex(x, 0)) == 0 for x in (0.05, 0.5, 1.0, 1.6, 10.0))
count = [sum(row.count(k) for row in GRID) for k in range(3)]
assert all(abs(c / (N * N) - 1 / 3) < 0.01 for c in count), count
ray = {GRID[i][j] for i in (N // 2 - 1, N // 2) for j in range(N // 4)}
assert ray >= {0, 1, 2}

COLS = [tint(f"series{k + 1}", 0.45) for k in range(3)]

ALT = ("A square picture of the complex plane from -1.6 to 1.6 in both directions, in three colours. Each colour "
       "fills the region of starting points from which Newton's method goes to one of the cube roots of 1, marked "
       "by dots at 1 and at -1/2 plus or minus 0.866 i. Each root has a large region around it, and the three regions "
       "meet along three lines of tiny blobs of all three colours, which repeat at smaller and smaller scales.")


@figure("c1-nle-newton-basins", size=(3.0, 3.0), aspect="equal", alt=ALT)
def basins(c):
    eps = 0.15 * H
    for i in range(N):
        y = -R + i * H
        j = 0
        while j < N:
            k, j0 = GRID[i][j], j
            while j < N and GRID[i][j] == k:
                j += 1
            if k >= 0:
                x0, x1 = -R + j0 * H, -R + j * H + eps
                c.polygon([(x0, y), (x1, y), (x1, y + H + eps), (x0, y + H + eps)], fill=COLS[k], color=None,
                          width=0)
    c.polygon([(-R, -R), (R, -R), (R, R), (-R, R)], color="ink", width=style.AXIS)
    for r in ROOTS:
        c.point((r.real, r.imag), r=1.8)
    c.label((1, 0), "1", pos="above right", size="footnotesize")
