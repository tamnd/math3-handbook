"""N12, Chapter 3, fig:spbd-hermite. The eigenvalues of the Fourier transform and their Hermite functions.

The eigenvalues 1, -i, -1, i of the Fourier transform lie on the unit circle; next to (-i)^n the program draws a small
graph of the Hermite function h_n(x) = H_n(x) e^{-x^2/2}, scaled to height 1, for |x| <= 4. It checks the eigenvalue
relation in the unitary normalization (F f)(xi) = (2 pi)^{-1/2} int f(x) e^{-i x xi} dx: F h_n = (-i)^n h_n at
several xi, by a Riemann sum on [-12, 12]. (The text's convention with e^{-2 pi i x xi} rescales x by sqrt(2 pi) and
has the same eigenvalues.)
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

XQ = np.linspace(-12, 12, 4801)
DX = XQ[1] - XQ[0]


def hermite(n, x):
    h0, h1 = np.ones_like(x), 2 * x
    if n == 0:
        h = h0
    else:
        for _ in range(n - 1):
            h0, h1 = h1, 2 * x * h1 - 2 * (_ + 1) * h0
        h = h1
    return h * np.exp(-x * x / 2)


for n in range(4):
    for xi in (0.3, 1.1, 2.0):
        ft = np.sum(hermite(n, XQ) * np.exp(-1j * XQ * xi)) * DX / math.sqrt(2 * math.pi)
        assert abs(ft - (-1j) ** n * hermite(n, np.array([xi]))[0]) < 1e-9, (n, xi)
XS = np.linspace(-4, 4, 161)
GRAPHS = []
for n in range(4):
    y = hermite(n, XS)
    GRAPHS.append(y / np.abs(y).max())
EIG = [(1, 0), (0, -1), (-1, 0), (0, 1)]
WHERE = [(1.95, 0), (0, -1.55), (-1.95, 0), (0, 1.55)]

ALT = ("The unit circle with four dots at 1, -i, -1 and i. Beside each dot a small graph: at 1 the Gaussian bump e0, "
       "at -i the odd function e1 with one sign change, at -1 the even function e2 with two sign changes, and at i "
       "the odd function e3 with three sign changes.")


@figure("n12-spbd-hermite", size=(WIDE, 2.7), alt=ALT)
def hermite_fig(c):
    c.view(-2.75, 2.75, -1.95, 1.95)
    c.path([(-1.3, 0), (1.3, 0)], color="light", width=0.4)
    c.path([(0, -1.3), (0, 1.3)], color="light", width=0.4)
    c.circle((0, 0), 1, color="muted", width=0.6)
    names = ["1", "-i", "-1", "i"]
    lpos = ["below left", "above right", "below right", "below right"]
    for n in range(4):
        c.point(EIG[n], names[n], pos=lpos[n], color="accent", r=2.0, size="scriptsize")
        cx, cy = WHERE[n]
        c.path([(cx - 0.55, cy), (cx + 0.55, cy)], color="light", width=0.4)
        c.curve([(cx + 0.13 * x, cy + 0.3 * y) for x, y in zip(XS, GRAPHS[n])], color="ink", width=0.8)
        c.label((cx + 0.55, cy + 0.3), f"e_{n}", pos="right", size="scriptsize")
