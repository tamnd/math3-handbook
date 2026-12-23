"""N12, Chapter 11, fig:trid-birman-schwinger. Eigenvalues of K_E for the well V = -12 on the unit ball in R^3.

On functions u(r) Y(theta) with angular momentum l, with u = r psi, the operator K_E = W R_E W, W = sqrt(12) on
(0, 1), acts as 12 G_l on L^2(0, 1), where G_l is the Green function of -u'' + l(l + 1) u / r^2 + E u on (0, inf):
G_0(r, s) = sinh(k r<) exp(-k r>) / k and G_1(r, s) = -f(k r<) h(k r>) / (k W) with k = sqrt(E),
f(x) = cosh x - sinh(x)/x, h(x) = exp(-x)(1 + 1/x) and the Wronskian W = f h' - f' h. The eigenvalues are computed
by the Nystrom method with 120 Gauss-Legendre points. A bound state of H = -Delta + V at -E is a crossing of the
level 1. (a) The two largest eigenvalues for l = 0 and the largest for l = 1, for 0 < E <= 12. (b) The same
against log10 E. The program checks the Nystrom values at E -> 0 against g/((k - 1/2)^2 pi^2) for l = 0, and that
the crossings agree to 1e-3 with the energies from matching the solutions at r = 1: E = 6.3214 (l = 0) and
E = 1.1241 (l = 1), so H has 1 + 3 = 4 negative eigenvalues; at E = 0
the second eigenvalue for l = 0 and the largest for l = 2, with the kernel r<^3/(5 r>^2), are below 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

G = 12.0
XG, WG = np.polynomial.legendre.leggauss(120)
R = (XG + 1) / 2
W = WG / 2
SW = np.sqrt(W)


def green(l, E):
    k = math.sqrt(E)
    lo = np.minimum.outer(R, R)
    hi = np.maximum.outer(R, R)
    if l == 0:
        return np.sinh(k * lo) * np.exp(-k * hi) / k
    f = lambda x: np.where(x < 1e-2, x ** 2 / 3 + x ** 4 / 30, np.cosh(x) - np.sinh(x) / np.maximum(x, 1e-2))
    fp = lambda x: np.sinh(x) - np.cosh(x) / x + np.sinh(x) / x ** 2
    h = lambda x: np.exp(-x) * (1 + 1 / x)
    hp = lambda x: -np.exp(-x) * (1 + 1 / x + 1 / x ** 2)
    x0 = 1.0
    wr = f(x0) * hp(x0) - fp(x0) * h(x0)
    return -f(k * lo) * h(k * hi) / (k * wr)


def eig(l, E):
    m = G * SW[:, None] * green(l, E) * SW[None, :]
    return np.sort(np.linalg.eigvalsh(m))[::-1]


def match(l, E):
    q, k = math.sqrt(G - E), math.sqrt(E)
    if l == 0:
        return q / math.tan(q) + k
    u = math.sin(q) / q - math.cos(q)
    du = math.cos(q) - math.sin(q) / q + q * math.sin(q)
    h = math.exp(-k) * (1 + 1 / k)
    dh = -k * math.exp(-k) * (1 + 1 / k + 1 / k ** 2)
    return du / u - dh / h


def root(f, a, b):
    fa = f(a)
    for _ in range(80):
        m = (a + b) / 2
        if (f(m) < 0) == (fa < 0):
            a, fa = m, f(m)
        else:
            b = m
    return (a + b) / 2


ES = root(lambda e: match(0, e), 4.0, 9.0)
EP = root(lambda e: match(1, e), 0.5, 2.0)
assert abs(ES - 6.3214) < 1e-4 and abs(EP - 1.1241) < 1e-4
E0 = eig(0, 1e-8)
assert np.allclose(E0[:3], [G / ((k - 0.5) ** 2 * math.pi ** 2) for k in (1, 2, 3)], rtol=1e-3)
assert abs(eig(0, ES)[0] - 1) < 1e-3 and eig(0, ES)[1] < 0.5
assert abs(eig(1, EP)[0] - 1) < 1e-3 and eig(1, 1e-6)[1] < 1
assert E0[1] < 1
D0 = np.minimum.outer(R, R) ** 3 / (5 * np.maximum.outer(R, R) ** 2)
assert np.linalg.eigvalsh(G * SW[:, None] * D0 * SW[None, :])[-1] < 1
EGRID = np.linspace(0.02, 12, 120)
LGRID = np.linspace(-3, math.log10(12), 120)
CURVES = {}
for name, l, j in (("s1", 0, 0), ("s2", 0, 1), ("p1", 1, 0)):
    CURVES[name] = ([eig(l, e)[j] for e in EGRID], [eig(l, 10 ** x)[j] for x in LGRID])
assert all(b < a for a, b in zip(CURVES["s1"][0], CURVES["s1"][0][1:]))

ALT = ("Two panels. Left: three decreasing curves against E from 0 to 12, the largest eigenvalue for l = 0 "
       "(solid, from about 4.9), the second for l = 0 (solid, from about 0.5) and the largest for l = 1 (dashed, "
       "from about 1.2), with a horizontal line at 1; the first solid curve crosses it near E = 6.3, the dashed "
       "one near E = 1.1. Right: the same curves against log10 E from -3 to 1.08.")


@figure("n12-trid-birman-schwinger", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def bs(a, b):
    a.axes(0, 12.5, 0, 5, xlabel="E", ylabel="", xticks=[2, 4, 6, 8, 10, 12], yticks=[1, 2, 3, 4, 5], over=0.3)
    b.axes(-3, 1.2, 0, 5, xlabel="\\log_{10} E", ylabel="", xticks=[-3, -2, -1, 0, 1], yticks=[1, 2, 3, 4, 5],
           origin=(-3, 0), over=0.05)
    for p, grid, i, x0, x1 in ((a, EGRID, 0, 0, 12.5), (b, LGRID, 1, -3, 1.2)):
        p.segment((x0, 1), (x1, 1), color="muted", width=0.5)
        p.curve(list(zip(grid, CURVES["s1"][i])), color="series1")
        p.curve(list(zip(grid, CURVES["s2"][i])), color="series1", width=0.6)
        p.curve(list(zip(grid, CURVES["p1"][i])), color="series2", dash="dashed")
    a.point((ES, 1), color="ink", r=1.3)
    a.point((EP, 1), color="ink", r=1.3)
    a.label((ES, 1), "E = 6.32", pos="above right", size="scriptsize")
    b.point((math.log10(EP), 1), color="ink", r=1.3)
    b.point((math.log10(ES), 1), color="ink", r=1.3)
    a.caption = r"eigenvalues of $K_E$ against $E$"
    b.caption = r"against $\log_{10} E$"
