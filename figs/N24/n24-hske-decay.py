"""N24, Chapter 3, fig:hske-decay. The singular values of the kernels min(x, y) and exp(-(x - y)^2) on [0, 1]^2.

The first list is 1/((n - 1/2)^2 pi^2). The second one comes from the matrix sqrt(w_i) k(x_i, x_j) sqrt(w_j) of a Gauss
rule with 30 nodes. The program checks the values of the table in Section 3.1, and that exactly five numbers of the
second list are over 10^(-6).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 9
_x, _w = np.polynomial.legendre.leggauss(30)
_x, _w = (_x + 1) / 2, np.sqrt(_w / 2)
SMOOTH = np.linalg.svd(_w[:, None] * np.exp(-(_x[:, None] - _x[None, :]) ** 2) * _w[None, :])[1][:N]
CORNER = [1 / ((n - 0.5) * math.pi) ** 2 for n in range(1, N + 1)]
for _v, _u in zip(SMOOTH, (0.86484168, 0.12621863, 0.0085586432, 0.00036901172, 1.1739531e-5, 2.967462e-7)):
    assert abs(_v / _u - 1) < 1e-6
assert abs(CORNER[0] - 0.4053) < 5e-5 and abs(CORNER[4] - 0.0050) < 5e-5
assert sum(v > 1e-6 for v in SMOOTH) == 5

ALT = ("Two sequences of dots for n from 1 to 9 on a logarithmic scale. The dots for min(x, y) start at 0.4 and fall "
       "slowly to about 0.001. The dots for the kernel exp(-(x - y) squared) start at 0.9 and fall faster and faster, to "
       "about 10 to the power -12 at n = 9. A dashed horizontal line stands at 10 to the power -6. Five dots of the "
       "second sequence are above it.")


@figure("n24-hske-decay", size=(FULL * 0.75, 2.6), aspect="auto", alt=ALT)
def decay(c):
    c.axes(0, N + 0.3, -12, 0, xlabel="n", ylabel="s_n", xticks=list(range(1, N + 1)), yticks=[-12, -9, -6, -3, 0],
           yticklabels=["10^{-12}", "10^{-9}", "10^{-6}", "10^{-3}", "1"], over=0.5, zero="", origin=(0, -12))
    c.segment((0, -6), (N + 0.3, -6), color="muted", width=0.8, dash="dashed")
    for v, col in ((CORNER, "series1"), (SMOOTH, "series2")):
        pts = [(n + 1, math.log10(s)) for n, s in enumerate(v)]
        c.polyline(pts, color=col, width=0.6)
        c.points(pts, color=col, r=1.9)
    c.label((6, math.log10(CORNER[5])), r"\min(x, y)", pos="above", size="footnotesize", color="series1", gap=5)
    c.label((5, math.log10(SMOOTH[4])), "e^{-(x - y)^2}", pos="above right", size="footnotesize", color="series2", gap=4)
