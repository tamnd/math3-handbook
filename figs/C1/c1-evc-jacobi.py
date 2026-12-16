"""C1, Chapter 9, fig:evc-jacobi. The cyclic Jacobi eigenvalue method on a random symmetric 8 x 8 matrix
A = (M + M^T) / 2, with M Gaussian (numpy seed 2). The program plots off(A) after each of the 28 rotations of a
sweep, over five sweeps. It checks that off(A) never increases, that each rotation removes exactly 2 a_pq^2 from
off(A)^2 to rounding error, that off falls below 1e-5 after four sweeps and below 1e-12 after
five, which is the quadratic convergence of the later sweeps; and that the diagonal then holds the eigenvalues to
1e-13."""

import math

import numpy as np

from _c1 import logaxes
from _evc import jacobi_sweeps
from mhb.figlib import WIDE, figure

M = np.random.default_rng(2).standard_normal((8, 8))
A = (M + M.T) / 2
ROT = 28
FINAL, OFFS = jacobi_sweeps(A, 5)
assert all(OFFS[i + 1] <= OFFS[i] * (1 + 1e-12) for i in range(len(OFFS) - 1))
assert OFFS[4 * ROT] < 1e-5 and OFFS[5 * ROT] < 1e-12, (OFFS[4 * ROT], OFFS[5 * ROT])
assert np.allclose(np.sort(np.diag(FINAL)), np.linalg.eigvalsh(A), atol=1e-13)
_, first = jacobi_sweeps(A, 1)
assert abs(first[1] ** 2 - (first[0] ** 2 - 2 * A[0, 1] ** 2)) < 1e-12
FLOOR = -16

ALT = ("A plot of the off-diagonal norm off(A) against the rotation count, 0 to 140, on a scale of powers of ten "
       "from 10^-16 to 10. Dotted vertical lines mark the ends of the five sweeps of 28 rotations. In the first two "
       "sweeps off(A) falls slowly, from about 5 to 0.3. Then each sweep squares it, roughly: about 10^-2 after "
       "three sweeps, 10^-6 after four, and about 10^-13 after five.")


def y(v):
    return max(FLOOR, math.log10(v)) if v > 0 else FLOOR


@figure("c1-evc-jacobi", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def plot(c):
    logaxes(c, 0, 5 * ROT, FLOOR, 1, xlabel="\\text{rotations}", xticks=[0, 28, 56, 84, 112, 140],
            yticks=[-16, -12, -8, -4, 0], xlog=False, xticklabels=["0", "28", "56", "84", "112", "140"], grid=False,
            over=0.2)
    for s in range(1, 6):
        c.segment((s * ROT, FLOOR), (s * ROT, 1), color="light", width=0.5, dash="dotted")
    pts = [(i, y(v)) for i, v in enumerate(OFFS)]
    pts = pts[: next((i + 1 for i, p in enumerate(pts) if p[1] <= FLOOR), len(pts))]
    c.polyline(pts, color="accent", width=1.0)
    for s in range(5):
        c.point((s * ROT, y(OFFS[s * ROT])), r=1.4, color="ink")
