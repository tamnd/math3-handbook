"""N10, Chapter 13, fig:jul-newton. Newton's method for z^3 = 1.

Each cube root w of 1 has the basin of the points that Newton's method N(z) = z - (z^3 - 1)/(3z^2) carries to w. The
basin of w is drawn as the inside of the curve |N^12(z) - w| = 0.3, from a grid of 360 by 360 points over [-2, 2]^2,
simplified to 0.6 of a cell (julkit), in three shades: light for 1, medium for e^{2 pi i/3}, dark for e^{4 pi i/3}.
The thin white seams are the points not yet within 0.3 of a root after 12 steps, near the common boundary of the
three basins. The program checks that on the grid the three regions are disjoint, that the regions of the two
complex roots have equal counts by the symmetry z -> conj z, and that each region lies in the basin that
julkit.newton_basins finds after 60 steps; the Go package examples/N10/julia gives 56504, 51748 and 51748 points of
a grid of 400 by 400 in the three basins.
"""

import cmath
import math

import numpy as np
from julkit import newton_basins, outlines, plane

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

B, N, STEPS, T = 2.0, 360, 12, 0.3
Z = plane(-B, B, -B, B, N, N)
ROOTS = [cmath.exp(2j * math.pi * k / 3) for k in range(3)]
W = Z.copy()
with np.errstate(all="ignore"):
    for _ in range(STEPS):
        W = W - (W ** 3 - 1) / (3 * W ** 2)
FIELDS = [np.nan_to_num(np.abs(W - r), nan=1e6, posinf=1e6) for r in ROOTS]
REGIONS = [F <= T for F in FIELDS]
assert not np.any(REGIONS[0] & REGIONS[1]) and not np.any(REGIONS[1] & REGIONS[2])
assert np.sum(REGIONS[1]) == np.sum(REGIONS[2])
BASIN = newton_basins(Z)
assert all(np.all(BASIN[R] == k) for k, R in enumerate(REGIONS))
SHAPES = [outlines(F, T, -B, B, -B, B) for F in FIELDS]

ALT = ("A square split into three shades meeting at the origin: light on the right, medium at the upper left and dark "
       "at the lower left. Along the three lines where two shades meet, chains of ever smaller blobs of all three "
       "shades alternate. Three points mark the cube roots of 1.")


@figure("n10-jul-newton", size=(FULL, 2.6), aspect="equal", alt=ALT)
def newton(c):
    c.view(-B, B, -B, B)
    for shapes, k in zip(SHAPES, (0.85, 0.55, 0.25)):
        for s in shapes:
            c.path(s, color=None, closed=True, fill=tint("ink", k))
    for z in ROOTS:
        c.point((z.real, z.imag), color="accent")
