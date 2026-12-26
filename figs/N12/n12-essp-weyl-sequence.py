"""N12, Chapter 8, fig:essp-weyl-sequence. A Weyl sequence for the free Laplacian at k^2 = 4.

u_n(x) = L_n^(-1/2) phi((x - c_n)/L_n) e^(ikx) with L_n = 2^n, c_n = 4^n, k = 2 and phi = c exp(-1/(1 - x^2)) of
norm 1. (a) Re u_1, Re u_2, Re u_3. (b) ||(H_0 - k^2) u_n|| against L_n on log scales, with the dashed line
4 ||phi'|| / L_n. The norm is ( ||phi''||^2 / L_n^4 + 4 k^2 ||phi'||^2 / L_n^2 )^(1/2), since phi is real; the
program checks this against a second difference of u_n on a grid for n = 1, ..., 5, checks ||u_n|| = 1, and checks
that the supports (4^n - 2^n, 4^n + 2^n) are disjoint.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

K = 2.0
T = np.linspace(-1, 1, 200001)[1:-1]
DT = T[1] - T[0]
B = np.exp(-1 / (1 - T ** 2))
C = 1 / math.sqrt(np.sum(B ** 2) * DT)
P1 = C * B * (-2 * T / (1 - T ** 2) ** 2)
P2 = np.gradient(P1, DT)
N1 = math.sqrt(np.sum(P1 ** 2) * DT)
N2 = math.sqrt(np.sum(P2 ** 2) * DT)


def phi(t):
    t = np.asarray(t, dtype=float)
    out = np.zeros_like(t)
    m = np.abs(t) < 1
    out[m] = C * np.exp(-1 / (1 - t[m] ** 2))
    return out


def norm(n):
    L = 2.0 ** n
    return math.sqrt(N2 ** 2 / L ** 4 + 4 * K ** 2 * N1 ** 2 / L ** 2)


for n in range(1, 6):
    L, c = 2.0 ** n, 4.0 ** n
    h = L / 8000
    x = np.arange(c - L, c + L + h / 2, h)
    u = L ** -0.5 * phi((x - c) / L) * np.exp(1j * K * x)
    assert abs(math.sqrt(np.sum(np.abs(u) ** 2) * h) - 1) < 1e-6
    r = -(u[2:] - 2 * u[1:-1] + u[:-2]) / h ** 2 - K ** 2 * u[1:-1]
    assert abs(math.sqrt(np.sum(np.abs(r) ** 2) * h) / norm(n) - 1) < 1e-3, n
    assert 4.0 ** (n + 1) - 2.0 ** (n + 1) > c + L

NS = list(range(1, 11))

ALT = ("Two panels. Left: three oscillating wave packets on the x axis from 0 to 75, between 2 and 6, between 12 "
       "and 20 and between 56 and 72, each wider and lower than the one before. Right: on log scales, the norm "
       "of (H_0 - 4) u_n for L_n = 2 up to 1024, ten dots that fall on a straight line, close to a dashed line "
       "of slope -1.")


@figure("n12-essp-weyl-sequence", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def weyl_sequence(a, b):
    a.axes(0, 75, -0.7, 0.7, xlabel="x", ylabel="", xticks=[4, 16, 64], yticks=[-0.5, 0, 0.5],
           origin=(0, -0.7))
    a.segment((0, 0), (75, 0), color="muted", width=0.4)
    for n, col in ((1, "series1"), (2, "series2"), (3, "series3")):
        L, c = 2.0 ** n, 4.0 ** n
        xs = np.linspace(c - L, c + L, 600)
        ys = L ** -0.5 * phi((xs - c) / L) * np.cos(K * xs)
        a.curve(list(zip(xs, ys)), color=col, width=0.8)
        a.label((c, L ** -0.5 * C * math.exp(-1)), f"u_{n}", pos="above", size="scriptsize", color=col)
    b.axes(0.5, 10.5, -2.6, 1.0, xlabel="L_n", ylabel="", xticks=[1, 4, 7, 10],
           xticklabels=["2", "2^4", "2^7", "2^{10}"], yticks=[-2, -1, 0],
           yticklabels=["10^{-2}", "10^{-1}", "1"], origin=(0.5, -2.6))
    b.segment((0.5, math.log10(4 * N1) - 0.5 * math.log10(2)), (10.5, math.log10(4 * N1) - 10.5 * math.log10(2)),
              color="muted", width=0.6, dash="dashed")
    pts = [(n, math.log10(norm(n))) for n in NS]
    for p in pts:
        b.point(p, color="series1", r=1.4)
    b.label((7.5, math.log10(4 * N1) - 7.5 * math.log10(2)), "4 \\lVert \\varphi' \\rVert / L_n",
            pos="above right", size="scriptsize", color="muted")
    a.caption = r"$\mathrm{Re}\, u_1, \mathrm{Re}\, u_2, \mathrm{Re}\, u_3$"
    b.caption = r"$\lVert (H_0 - 4) u_n \rVert$"
