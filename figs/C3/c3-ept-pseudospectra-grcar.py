"""C3, Chapter 6, fig:ept-pseudospectra-grcar. The Grcar matrix G of order 32: -1 below the diagonal, 1 on the
diagonal and on the three diagonals above it. The program computes log10 sigma_min(z I - G) on a grid of 81 by 71
points over [-1, 3] x [0, 3.5] and mirrors it, since G is real, and draws the boundaries of the eps-pseudospectra
for eps = 10^{-1}, 10^{-3} and 10^{-5} with the eigenvalues computed by numpy. It checks that the eigenvalues have
real parts in [0.08, 1.66] and imaginary parts up to 2.25, that the eps = 10^{-1} set reaches 2.9 up the imaginary
axis while z = 0 is outside it (sigma_min(G) = 0.95), that the condition numbers of the eigenvalues run from
16 to 1.5 * 10^4, and that the eps = 10^{-5} set has grid points 0.11 away from every eigenvalue, 10^4 times eps.
On the grid the eps = 10^{-5} set has components holding 6, 6, 1 and 1 eigenvalues, and the eps = 10^{-3} set
components holding 10, 10, 6, 1 and 1."""

import math

import numpy as np

from _ept import eig_condition, grcar, smin
from _gmr import contours
from mhb.figlib import WIDE, figure

N = 32
G = grcar(N)
EV = np.linalg.eigvals(G)
assert 0.08 < EV.real.min() and EV.real.max() < 1.66 and 2.24 < np.abs(EV.imag).max() < 2.25
assert abs(smin(G, 0) - 0.95) < 0.005
_, KAP = eig_condition(G)
assert 15.9 < KAP.min() < 16.1 and 1.4e4 < KAP.max() < 1.5e4
XS = np.linspace(-1, 3, 81)
YS = np.linspace(0, 3.5, 71)
HALF = np.array([[math.log10(smin(G, x + 1j * y)) for x in XS] for y in YS])
FULL = np.vstack([HALF[:0:-1], HALF])
YY = np.concatenate([-YS[:0:-1], YS])
LEVELS = (-1, -3, -5)
LINES = {e: contours(XS, YY, FULL, e) for e in LEVELS}
TOP = max(p[1] for line in LINES[-1] for p in line)
assert 2.9 < TOP < 3.0
FAR = max(np.abs(EV - (x + 1j * y)).min() for i, y in enumerate(YS) for j, x in enumerate(XS) if HALF[i, j] < -5)
assert 0.1 < FAR < 0.12


def holdings(e):
    """The numbers of eigenvalues in the grid components of the set log10 sigma_min < e, largest first."""
    inside = FULL < e
    lab = -np.ones(inside.shape, int)
    count = 0
    for start in zip(*np.nonzero(inside)):
        if lab[start] >= 0:
            continue
        lab[start] = count
        stack = [start]
        while stack:
            i, j = stack.pop()
            for p, q in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= p < len(YY) and 0 <= q < len(XS) and inside[p, q] and lab[p, q] < 0:
                    lab[p, q] = count
                    stack.append((p, q))
        count += 1
    held = [0] * count
    for z in EV:
        k = lab[int(np.abs(YY - z.imag).argmin()), int(np.abs(XS - z.real).argmin())]
        if k >= 0:
            held[k] += 1
    return sorted(held, reverse=True)


assert holdings(-5) == [6, 6, 1, 1] and holdings(-3) == [10, 10, 6, 1, 1]

ALT = ("The complex plane from -1 to 3 across and -3.5 to 3.5 up. Thirty-two black dots, the eigenvalues of the "
       "Grcar matrix, lie on an arch from about 0.1 to 1.7 in real part and up to 2.25 in height, mirrored below "
       "the axis. Nested closed curves surround them. For eps = 10^{-5} two curves enclose the six eigenvalues at "
       "each end of the arch, and two small ones hold one eigenvalue each. For 10^{-3} two curves enclose ten "
       "eigenvalues at each end, one encloses six in the middle, and two small ones hold one each. The curve for "
       "10^{-1} is a large kidney shape from -0.5 to 2.6 that reaches height 2.9.")


@figure("c3-ept-pseudospectra-grcar", size=(WIDE, 3.6), alt=ALT)
def pseudospectra_grcar(c):
    c.axes(-1, 3, -3.4, 3.4, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[1, 2],
           yticks=[-3, -2, -1, 1, 2, 3], origin=(0, 0), zero="", grid=False, over=0.3,
           halo=["x1"])  # the outer contour passes the 1
    for e, col in zip(LEVELS, ("ink", "accent", "muted")):
        for line in LINES[e]:
            c.path(line, color=col, width=0.7)
    for z in EV:
        c.point((z.real, z.imag), r=0.9, color="ink")
    c.label((2.3, 2.3), r"10^{-1}", pos="right", size="scriptsize")
    c.label((1.1, 2.05), r"10^{-3}", pos="right", size="scriptsize")
    c.label((0.9, -1.78), r"10^{-5}", pos="center", size="scriptsize")
