"""N12, Chapter 9, fig:mmax-ritz. Ritz values of -d^2/dx^2 + x^4 in the span of n Hermite functions.

The matrix of A = -d^2/dx^2 + x^4 in the Hermite functions g_0, ..., g_{n-1} is diag(2i + 1) - X^2 + X^4 with the
exact top left block of the powers of the position matrix X. (a) The Ritz values nu_1, ..., nu_4 against
n = 1, ..., 24, with the eigenvalues mu_k (dashed) from n = 80. (b) log10(nu_k - mu_k) against n, all above
1e-9. The program checks that each nu_k decreases in n and stays above mu_k, and the four values of mu_k quoted in
the text.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def matrix(n):
    m = n + 4
    x = np.zeros((m, m))
    for k in range(1, m):
        x[k - 1, k] = x[k, k - 1] = math.sqrt(k / 2)
    x2 = x @ x
    return -x2[:n, :n] + (x2 @ x2)[:n, :n] + np.diag(2 * np.arange(n) + 1.0)


MU = np.linalg.eigvalsh(matrix(80))[:4]
assert np.allclose(MU, np.linalg.eigvalsh(matrix(100))[:4], atol=1e-10, rtol=0)
for m, v in zip(MU, (1.0604, 3.7997, 7.4557, 11.6447)):
    assert abs(m - v) < 5e-5
NS = list(range(1, 25))
NU = {n: np.linalg.eigvalsh(matrix(n))[:4] for n in NS}
for k in range(4):
    seq = [NU[n][k] for n in NS if n > k]
    assert all(b <= a + 1e-12 for a, b in zip(seq, seq[1:]))
    assert min(seq) >= MU[k] - 1e-12
assert abs(NU[1][0] - 1.25) < 1e-14 and 7e-8 < NU[24][0] - MU[0] < 9e-8
assert all(1e-9 < NU[n][k] - MU[k] < 100 for n in NS for k in range(min(n, 4)))
TOP = 4 * math.ceil(max(NU[n][k] for n in NS for k in range(min(n, 4))) / 4)

ALT = ("Two panels. Left: four sequences of dots against n from 1 to 24, starting at n = 1, 2, 3, 4 and falling "
       "in steps onto dashed lines at 1.06, 3.80, 7.46 and 11.64. Right: the logarithm of the errors against n; "
       "each sequence falls roughly along a straight line, the lowest fastest, to about 1e-7 at n = 24 for the "
       "first.")

COLS = ("series1", "series2", "series3", "series4")


@figure("n12-mmax-ritz", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def ritz(a, b):
    a.axes(0, 25, 0, TOP, xlabel="n", ylabel="", xticks=[4, 8, 12, 16, 20, 24],
           yticks=list(range(4, TOP + 1, 4)), over=1)
    for k in range(4):
        a.segment((0, MU[k]), (25, MU[k]), color="muted", width=0.5, dash="dashed")
        pts = [(n, float(NU[n][k])) for n in NS if n > k]
        a.curve(pts, color=COLS[k], width=0.6)
        for p in pts:
            a.point(p, color=COLS[k], r=1.0)
        a.label((25, MU[k]), f"\\mu_{k + 1}", pos="right", size="scriptsize", color=COLS[k])
    b.axes(0, 25, -9, 2, xlabel="n", ylabel="\\log_{10}(\\nu_k - \\mu_k)", xticks=[4, 8, 12, 16, 20, 24],
           yticks=[-8, -6, -4, -2, 0, 2], origin=(0, -9), over=1)
    for k in range(4):
        pts = [(n, math.log10(NU[n][k] - MU[k])) for n in NS if n > k]
        b.curve(pts, color=COLS[k], width=0.6)
        for p in pts:
            b.point(p, color=COLS[k], r=1.0)
    a.caption = r"$\nu_1, \ldots, \nu_4$ against $n$"
    b.caption = r"the errors $\nu_k - \mu_k$"
