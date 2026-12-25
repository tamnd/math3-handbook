"""P6, Chapter 2, fig:itoi-wiener. Haar functions and the partial sums of the Haar series of a Brownian path.

(a) psi_{0,0}, psi_{1,0} and psi_{1,1}, with psi_{j,k}(t) = 2^{j/2} on [k 2^-j, (k + 1/2) 2^-j) and -2^{j/2} on the
other half. (b) A path of 1024 steps on [0, 1] from numpy's default generator with the seed 12, and the partial sums of
eq:itoi-haar-series over 1 and the psi_{j,k} with j < n, for n = 1, 3 and 6. The program computes the coefficients
Z = int psi dB as sums over the grid and checks that each partial sum is the polygon through B at the points m 2^-n.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _itoi import thin, walk

N = 1024
B = walk(np.random.default_rng(12), N, 1 / N)
T = np.linspace(0, 1, N + 1)
D = np.diff(B)


def psi(j, k, s):
    a, m, b = k / 2 ** j, (k + 0.5) / 2 ** j, (k + 1) / 2 ** j
    return 2 ** (j / 2) * (((a <= s) & (s < m)).astype(float) - ((m <= s) & (s < b)).astype(float))


def tent(j, k):
    """int_0^t psi_{j,k} at the grid points, exactly."""
    a, m, b = k / 2 ** j, (k + 0.5) / 2 ** j, (k + 1) / 2 ** j
    return 2 ** (j / 2) * np.clip(np.minimum(T - a, b - T), 0, m - a)


def partial(n):
    s = T * float(np.sum(D))
    mid = T[:-1]
    for j in range(n):
        for k in range(2 ** j):
            s = s + tent(j, k) * float(np.sum(psi(j, k, mid) * D))
    return s


PARTS = {n: partial(n) for n in (1, 3, 6)}
for n, s in PARTS.items():
    knots = np.arange(0, N + 1, N // 2 ** n)
    assert np.max(np.abs(s[knots] - B[knots])) < 1e-9
    assert np.max(np.abs(s - np.interp(T, T[knots], B[knots]))) < 1e-9
assert -1.5 < B.min() and B.max() < 1.5

ALT = ("Two panels. The first one shows three step functions: one with the values 1 and -1 on the two halves of the "
       "interval from 0 to 1, and two with the values 1.41 and -1.41 on the two halves of the first half and of the "
       "second half. The second one shows a ragged Brownian path and three polygons through it, with 2, 8 and 64 "
       "pieces. The one with 2 pieces looks like a single straight segment from 0 to about 0.71, because the path "
       "at 1/2 lies almost on that line. The finer polygons follow the path more closely.")


def steps(c, j, k, color, width):
    a, m, b = k / 2 ** j, (k + 0.5) / 2 ** j, (k + 1) / 2 ** j
    h = 2 ** (j / 2)
    c.path([(a, 0), (a, h), (m, h), (m, -h), (b, -h), (b, 0)], color=color, width=width)


@figure("p6-itoi-wiener", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def wiener(a, b):
    a.axes(0, 1, -1.6, 1.6, xlabel="t", ylabel="", xticks=[0.25, 0.5, 0.75, 1], yticks=[-1.41, -1, 1, 1.41],
           yticklabels=[r"-\sqrt{2}", "-1", "1", r"\sqrt{2}"], over=0.08, zero="0")
    steps(a, 0, 0, "series1", 1.2)
    steps(a, 1, 0, "series2", 0.8)
    steps(a, 1, 1, "series3", 0.8)
    a.label((0.125, 1.41), r"\psi_{1,0}", pos="above", color="series2", size="footnotesize")
    a.label((0.875, -1.41), r"\psi_{1,1}", pos="below", color="series3", size="footnotesize")
    a.label((0.375, 1), r"\psi_{0,0}", pos="below", color="series1", size="footnotesize")
    b.axes(0, 1, -1.5, 1.5, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-1, 0, 1], over=0.08, origin=(0, -1.5),
           zero="")
    b.curve(thin(T, B, 320), color="muted", width=0.5)
    for n, color in ((1, "series1"), (3, "series2"), (6, "series3")):
        knots = np.arange(0, N + 1, N // 2 ** n)
        b.path([(round(float(T[i]), 5), round(float(B[i]), 4)) for i in knots], color=color, width=0.8)
