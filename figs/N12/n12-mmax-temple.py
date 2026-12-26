"""N12, Chapter 9, fig:mmax-temple. Rayleigh-Ritz and Temple bounds for the ground state of -d^2/dx^2 + x^4.

For n Hermite functions, the upper bound is the lowest Ritz value e of the n x n matrix diag(2i + 1) - X^2 + X^4,
and the lower bound is e - (s - e^2)/(nu - e), where s is the squared norm of A u for the Ritz vector u, computed
exactly from the (n + 4) x n block, and nu = (3/4) 3^(4/3) (alg:mmax-temple). (a) The two bounds against
n = 4, 6, ..., 30, with mu_1 = 1.0603620905 dashed. (b) log10 of their distances from mu_1 against n = 4, 6, ..., 60,
above 1e-14. The program checks every entry of the table of the chapter to 1e-11, that the even n repeat the odd
n - 1, and that the upper bounds decrease.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

NU = 0.75 * 3 ** (4 / 3)


def full(m):
    x = np.zeros((m, m))
    for k in range(1, m):
        x[k - 1, k] = x[k, k - 1] = math.sqrt(k / 2)
    x2 = x @ x
    return -x2 + x2 @ x2 + np.diag(2 * np.arange(m) + 1.0)


def bounds(n):
    a = full(n + 8)[: n + 4, :n]
    val, vec = np.linalg.eigh(a[:n, :n])
    c = vec[:, 0]
    w = a @ c
    e = float(c @ w[:n])
    s = float(w @ w)
    return e, e - (s - e * e) / (NU - e)


MU1 = np.linalg.eigvalsh(full(124)[:120, :120])[0]
assert abs(MU1 - 1.0603620904841829) < 1e-13 and abs(NU - 3.2451) < 1e-4
TABLE = {2: (1.25, -0.504), 4: (1.071091654200, 0.904398942895), 8: (1.065027659535, 0.924230457674),
         12: (1.060452950654, 1.050753193820), 16: (1.060387843121, 1.059009894350),
         24: (1.060362169240, 1.060346896207), 40: (1.060362090614, 1.060362064351),
         60: (1.060362090484, 1.060362090458)}
B = {n: bounds(n) for n in range(1, 61)}
for n, (up, lo) in TABLE.items():
    tol = 5e-4 if n == 2 else 1e-11
    assert abs(B[n][0] - up) < tol and abs(B[n][1] - lo) < tol, n
for n in range(2, 61, 2):
    assert abs(B[n][0] - B[n - 1][0]) < 1e-13 and abs(B[n][1] - B[n - 1][1]) < 1e-10
assert all(B[n + 1][0] <= B[n][0] + 1e-13 for n in range(1, 60))
assert all(B[n][1] <= MU1 + 1e-12 <= B[n][0] + 2e-12 for n in range(3, 61))
EVEN = list(range(4, 61, 2))
DIST = {n: (B[n][0] - MU1, MU1 - B[n][1]) for n in EVEN}

ALT = ("Two panels. Left: against n from 4 to 30, upper bounds falling from 1.071 and lower bounds rising from "
       "0.904, with one step back at n = 8, both closing in on a dashed line at 1.0604 by n = 20. Right: the "
       "logarithms of the two distances from the eigenvalue against n from 4 to 60; both fall roughly along lines, "
       "the upper one faster, to about 1e-11 for the lower bound at n = 60.")


@figure("n12-mmax-temple", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def temple(a, b):
    def y(v):
        return 100 * (v - 0.88)

    a.axes(2, 31, 0, y(1.09), xlabel="n", ylabel="", xticks=[4, 10, 20, 30], yticks=[y(0.9), y(1.0), y(1.06)],
           yticklabels=["0.9", "1", "1.06"], origin=(2, 0), zero="", over=1)
    a.segment((2, y(MU1)), (31, y(MU1)), color="muted", width=0.5, dash="dashed")
    ns = [n for n in EVEN if n <= 30]
    for i, col, name, at, pos in ((0, "series1", "\\text{Ritz}", 0, "above"),
                                  (1, "series2", "\\text{Temple}", 2, "below right")):
        pts = [(n, y(B[n][i])) for n in ns]
        a.curve(pts, color=col, width=0.7)
        for p in pts:
            a.point(p, color=col, r=1.0)
        a.label(pts[at], name, pos=pos, size="scriptsize", color=col)
    b.axes(2, 61, -14, 0, xlabel="n", ylabel="\\log_{10} \\text{distance}", xticks=[4, 20, 40, 60],
           yticks=[-12, -8, -4, 0], origin=(2, -14), over=1.5)
    for i, col in ((0, "series1"), (1, "series2")):
        pts = [(n, math.log10(DIST[n][i])) for n in EVEN if DIST[n][i] > 1e-14]
        b.curve(pts, color=col, width=0.7)
        for p in pts:
            b.point(p, color=col, r=1.0)
    a.caption = r"the two bounds"
    b.caption = r"their distances from $\mu_1$"
