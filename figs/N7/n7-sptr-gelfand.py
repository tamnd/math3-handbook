"""N7, Chapter 8, fig:sptr-gelfand. The estimates ||V^n||^(1/n) of the spectral radius of the Volterra operator.

V is discretized at the midpoints of N equal cells: the matrix has h = 1/N below the diagonal, h/2 on it and 0
above it. The program computes ||V_N^n|| as the largest singular value for n = 1, ..., 20 and checks that the first
estimate is 2/pi to three digits, that the estimates decrease, and that they stay below the bound (1/n!)^(1/n). For
the right shift every power is an isometry, so the estimates are 1.
"""

import math

import numpy as np

from mhb.figlib import figure

N = 400
NMAX = 20
h = 1 / N
V = np.tril(np.full((N, N), h), -1) + np.eye(N) * h / 2
EST, P = [], np.eye(N)
for n in range(1, NMAX + 1):
    P = V @ P
    EST.append(np.linalg.norm(P, 2) ** (1 / n))
BOUND = [math.factorial(n) ** (-1 / n) for n in range(1, NMAX + 1)]

assert abs(EST[0] - 2 / math.pi) < 1e-3
assert all(a > b for a, b in zip(EST, EST[1:]))
assert all(e < b + 1e-12 for e, b in zip(EST[1:], BOUND[1:]))

ALT = ("A plot against n from 1 to 20. A row of hollow circles at the height 1 for the right shift. Below it, a "
       "line for the bound (1/n!) to the power 1/n, falling from 1 to about 0.12, and dots for the estimates of the "
       "Volterra operator just under the line, falling from about 0.64 to about 0.12.")


@figure("n7-sptr-gelfand", size=(3.6, 2.2), aspect="auto", alt=ALT)
def gelfand(c):
    c.axes(0, 21.5, 0, 1.15, xlabel="n", ylabel="", xticks=[5, 10, 15, 20], yticks=[0.5, 1], over=0.06)
    c.path([(n, b) for n, b in zip(range(1, NMAX + 1), BOUND)], color="ink", width=0.8)
    for n in range(1, NMAX + 1):
        c.point((n, 1.0), hollow=True, color="muted", r=1.6)
        c.point((n, EST[n - 1]), color="accent", r=1.5)
    c.label((10, 1.0), r"\lVert S^n \rVert^{1/n}", pos="above", size="scriptsize", gap=3)
    c.label((5, EST[4]), r"\lVert V^n \rVert^{1/n}", pos="below left", size="scriptsize", color="accent", gap=3)
    c.label((12, BOUND[11]), r"(1/n!)^{1/n}", pos="above right", size="scriptsize", gap=3)
