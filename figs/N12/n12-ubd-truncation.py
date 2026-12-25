"""N12, Chapter 1, fig:ubd-truncation. The eigenvalues of the difference matrices D_1 and D_0 for N = 8, 16, 32.

(D_alpha u)_j = N (u_j - u_{j-1}) with u_0 = alpha u_N. The eigenvalues of D_1 are N (1 - w) for the N-th roots of
unity w, on the circle of radius N about N; D_0 is N times a unipotent matrix, with the single eigenvalue N. The program
builds the matrices, checks their eigenvalues against these formulas, and checks the distances |lambda + 2 pi i| of
the eigenvalue N (1 - e^{2 pi i / N}) of D_1 nearest to -2 pi i: 2.42541, 1.22842, 0.61619 for N = 8, 16, 32.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

NS = (8, 16, 32)


def matrix(n, alpha):
    d = n * np.eye(n, dtype=complex)
    for j in range(1, n):
        d[j, j - 1] = -n
    d[0, n - 1] = -n * alpha
    return d


EIG1 = {}
for n in NS:
    ev = np.linalg.eigvals(matrix(n, 1))
    pred = [n * (1 - cmath.exp(2j * math.pi * k / n)) for k in range(n)]
    assert all(min(abs(e - p) for p in pred) < 1e-9 * n for e in ev)
    assert all(abs(abs(e - n) - n) < 1e-9 * n for e in ev)
    EIG1[n] = pred
    d0 = matrix(n, 0)
    assert np.allclose(np.linalg.matrix_power(d0 - n * np.eye(n), n), 0)   # (D_0 - N)^N = 0, so sigma(D_0) = {N}
dist = [abs(n * (1 - cmath.exp(2j * math.pi / n)) + 2j * math.pi) for n in NS]
assert [round(d, 5) for d in dist] == [2.42541, 1.22842, 0.61619]
KS = range(-5, 6)   # the points 2 pi i k with |2 pi k| < 33

ALT = ("The complex plane with the real axis from 0 to 64 and the imaginary axis from -32 to 32. Three circles "
       "through 0, of radii 8, 16 and 32 about the points 8, 16 and 32, carry the eigenvalues of D_1 as dots, 8, 16 "
       "and 32 of them. A square at the center of each circle marks the single eigenvalue N of D_0. Crosses on the "
       "imaginary axis mark the points 2 pi i k; near 0 the dots of the larger circles come close to them.")


def square(c, p, s, color):
    x, y = p
    c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], color=color, width=0.6,
              fill="white")


def cross(c, p, s):
    x, y = p
    c.segment((x - s, y - s), (x + s, y + s), color="ink", width=0.6)
    c.segment((x - s, y + s), (x + s, y - s), color="ink", width=0.6)


@figure("n12-ubd-truncation", size=(FULL * 0.75, 3.4), alt=ALT)
def truncation(c):
    c.axes(-4, 70, -34, 34, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[16, 32, 48],
           yticks=[-30, -20, -10, 10, 20, 30], over=2.0, zero="",
           bare=("x16", "x32"))
    for x in (16, 32):
        c.label((x + 0.9, -0.9), f"{x}", pos="below right", size="footnotesize", gap=1)
    for k in KS:
        cross(c, (0, 2 * math.pi * k), 0.9)
    for i, n in enumerate(NS):
        col = f"series{i + 1}"
        c.circle((n, 0), n, color=col, width=0.5)
        for e in EIG1[n]:
            c.point((e.real, e.imag), color=col, r=1.3)
        square(c, (n, 0), 0.9, col)
        c.label((n, n), f"N = {n}", pos="above", size="scriptsize", color=col, gap=2)
