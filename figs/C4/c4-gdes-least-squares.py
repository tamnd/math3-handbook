"""C4, Chapter 6, fig:gdes-least-squares. Gradient descent on an ill-conditioned least squares problem with noisy data:
the error first falls and then rises (semiconvergence), and the filter factors that explain it.

H is the Hilbert matrix of order 10, H_ij = 1/(i + j + 1) for i, j = 0, ..., 9, x_true = (1, ..., 1) and
b = H x_true + e with e_i = 0.01 (-1)^i ||H x_true|| / sqrt(10), so that ||e|| = 0.01 ||H x_true||. Gradient descent on
f(x) = ||Hx - b||^2 / 2 with the step 1/L, L = sigma_max^2, from x_0 = 0 has the closed form
x_k = sum_i phi_i (u_i^T b / sigma_i) v_i with the filter factors phi_i = 1 - (1 - sigma_i^2/L)^k. The program uses
it to find the error ||x_k - x_true|| for k = 1, ..., 10^6 and checks the values of the test TestSemiconvergence of
examples/C4/gradient, which runs the 10^6 steps: 1.23 at k = 10, 0.542 at 100, 0.339 at 1000, the least error 0.191
at k = 2949, 0.321 at 10^4, 1.16 at 10^5, 4.77 at 10^6. The exact least squares solution H^{-1} b has an error of
about 3 * 10^11. Panel (b) draws the filter factor phi(sigma) = 1 - (1 - sigma^2/L)^k for k = 10, 2949 and 10^6,
with dots at the ten singular values for k = 2949."""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 10
H = np.array([[1 / (i + j + 1) for j in range(N)] for i in range(N)])
XT = np.ones(N)
B0 = H @ XT
B = B0 + 0.01 * np.array([(-1) ** i for i in range(N)]) * np.linalg.norm(B0) / math.sqrt(N)
LAM, V = np.linalg.eigh(H)           # H is symmetric positive definite: its singular values are its eigenvalues
SMAX = LAM.max()
L = SMAX ** 2
C = V.T @ B


def phi(s, k):
    """The filter factor 1 - (1 - s^2/L)^k, computed without cancellation."""
    a = s * s / L
    if a >= 1:
        return 1.0
    return -math.expm1(k * math.log1p(-a))


def error(k):
    x = V @ (np.array([phi(s, k) for s in LAM]) * C / LAM)
    return float(np.linalg.norm(x - XT))


assert abs(SMAX - 1.7519) < 1e-4 and abs(LAM.min() - 1.093e-13) < 1e-15
for k, e in ((10, 1.228), (100, 0.5417), (1000, 0.3385), (2949, 0.1912), (10 ** 4, 0.3215), (10 ** 5, 1.159),
             (10 ** 6, 4.768)):
    assert abs(error(k) - e) < 1e-3, (k, error(k))
KB = min(range(2800, 3100), key=error)
assert KB == 2949
XLS = np.linalg.solve(H, B)
assert 1e11 < np.linalg.norm(XLS - XT) < 1e12

KS = sorted({int(round(10 ** (j / 40))) for j in range(241)} | {KB})
ERR = [(math.log10(k), error(k)) for k in KS]

ALT = ("Two panels. (a) The error of gradient descent against the number of steps k on a logarithmic axis from 1 to "
       "a million. The curve falls from about 1.6 to a least value 0.19 near k = 3000, marked by a dot, and then rises "
       "to 4.8. (b) Three S-shaped curves of the filter factor against the singular value on a logarithmic axis, for "
       "k = 10, 2949 and a million. Each curve is near 0 for small singular values and near 1 for large ones; the step "
       "moves left as k grows. Dots on the middle curve mark the ten singular values of the Hilbert matrix.")


@figure("c4-gdes-least-squares", size=(FULL, 2.4), panels=2, ratios=(1, 1.25), aspect="auto", alt=ALT)
def least_squares(a, b):
    a.view(-0.5, 6.9, -0.7, 5.6)
    a.axes(0, 6.2, 0, 5.0, xlabel="k", ylabel=r"\lVert x_k - \bar x \rVert", xticks=[0, 2, 4, 6],
           xticklabels=["1", "10^2", "10^4", "10^6"], yticks=[1, 2, 3, 4], over=0.3)
    a.curve(ERR)
    a.point((math.log10(KB), error(KB)))
    a.label((math.log10(KB), error(KB) + 0.5), "k = 2949", pos="above", size="footnotesize")
    a.caption = "the error against $k$"
    b.view(-14.5, 1.6, -0.25, 1.25)
    b.axes(-14, 0.8, 0, 1.0, xlabel=r"\sigma", ylabel=r"\varphi", xticks=[-12, -8, -4, 0],
           xticklabels=["10^{-12}", "10^{-8}", "10^{-4}", "1"], yticks=[1], over=0.4, origin=(-14, 0), zero="")
    for k, col, pos in ((10, "muted", (-1.2, 0.5)), (KB, "accent", (-2.6, 0.5)), (10 ** 6, "ink", (-3.9, 0.5))):
        pts = [(u, phi(10 ** u, k)) for u in np.linspace(-14, math.log10(SMAX), 400)]
        b.curve(pts, color=col, width=1.0)
    for s in LAM:
        b.point((math.log10(s), phi(s, KB)), color="accent", r=1.3)
    b.label((0.0, 0.45), "k = 10", pos="right", size="footnotesize")
    b.label((-1.25, 1.0), "2949", pos="above", size="footnotesize", color="accent")
    b.label((-3.3, 0.35), "10^6", pos="left", size="footnotesize")
    b.caption = r"the filter factor $\varphi$"
