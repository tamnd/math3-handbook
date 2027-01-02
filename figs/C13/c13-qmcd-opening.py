"""C13, Chapter 5, fig:qmcd-opening. Three sets of 256 points in the unit square: independent uniform points from
the generator PCG of Go's math/rand/v2 with the seed (2026, 51), which the program of examples/C13/qmc uses; the
16 x 16 grid of centres; and the first 256 Halton points phi_2(i), phi_3(i), i = 0, ..., 255.
Checked: the star discrepancies by the corner search are 0.0736, 0.0615 and 0.0188, as in Section 5.1; the grid
has 16 distinct values of x_1, and the Halton points have 256."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

import numpy as np  # noqa: E402

M64 = (1 << 64) - 1
MUL = (2549297995355413924 << 64) | 4865540595714422341
INC = (6364136223846793005 << 64) | 1442695040888963407


class PCG:
    """The generator rand.NewPCG(a, b) of Go, with the output DXSM and Float64 = (low 53 bits)/2^53."""

    def __init__(self, a, b):
        self.s = (a << 64) | b

    def float64(self):
        self.s = (self.s * MUL + INC) & ((1 << 128) - 1)
        hi, lo = self.s >> 64, self.s & M64
        hi ^= hi >> 32
        hi = (hi * 0xda942042e4dd58b5) & M64
        hi ^= hi >> 48
        hi = (hi * (lo | 1)) & M64
        return (hi & ((1 << 53) - 1)) / 2.0 ** 53


def radical_inverse(i, b):
    x, f = 0.0, 1.0 / b
    while i > 0:
        x += (i % b) * f
        i //= b
        f /= b
    return x


def star_discrepancy(p):
    """The sup of |A([0, a))/n - a_1 a_2| over the corners made of point coordinates and 1, open and closed."""
    n = len(p)
    xs = np.append(np.unique(p[:, 0]), 1.0)
    ys = np.append(np.unique(p[:, 1]), 1.0)
    lx = p[:, 0][None, :] < xs[:, None]
    ly = p[:, 1][None, :] < ys[:, None]
    ex = p[:, 0][None, :] <= xs[:, None]
    ey = p[:, 1][None, :] <= ys[:, None]
    vol = xs[:, None] * ys[None, :]
    op = (lx.astype(float) @ ly.T.astype(float)) / n
    cl = (ex.astype(float) @ ey.T.astype(float)) / n
    return max((vol - op).max(), (cl - vol).max())


R = PCG(2026, 51)
RANDOM = np.array([[R.float64(), R.float64()] for _ in range(256)])
GRID = np.array([[(i + 0.5) / 16, (j + 0.5) / 16] for i in range(16) for j in range(16)])
HALTON = np.array([[radical_inverse(i, 2), radical_inverse(i, 3)] for i in range(256)])
for pts, want in ((RANDOM, 0.0736), (GRID, 0.0615), (HALTON, 0.0188)):
    assert len(pts) == 256 and pts.min() >= 0 and pts.max() < 1
    assert abs(star_discrepancy(pts) - want) < 5e-5, (star_discrepancy(pts), want)
assert len(np.unique(GRID[:, 0])) == 16 and len(np.unique(HALTON[:, 0])) == 256

ALT = ("Three unit squares side by side, each with 256 dots. Left: random dots with visible clumps and empty "
       "patches. Middle: a regular 16 by 16 grid of dots. Right: Halton dots, spread evenly with no large empty "
       "patch and no visible rows.")


@figure("c13-qmcd-opening", size=(FULL, 1.95), panels=3, alt=ALT)
def draw(a, b, c):
    for cv, pts, name in ((a, RANDOM, "random"), (b, GRID, "grid"), (c, HALTON, "Halton")):
        cv.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted")
        cv.scatter(pts, color="accent", r=1.0)
        cv.text((0.5, 1.0), name, pos="above", size="footnotesize")
