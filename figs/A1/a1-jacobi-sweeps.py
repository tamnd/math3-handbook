"""A1, Chapter 12, fig:jacobi-sweeps. The size of the off-diagonal part during the cyclic Jacobi method.

off(A) is the square root of the sum of the squares of the entries off the diagonal. The program runs the cyclic
Jacobi method (alg:jacobi-eigen, the same rotation as examples/A1/jacobi) on random symmetric matrices of orders 10
and 50 (entries uniform in [-1, 1], fixed seeds) and records off(A) / off(A_0) after each sweep, until it is below
1e-14. The plot shows log10 of it: slow at first, then each sweep squares the size (quadratic convergence). In the
last sweep the computed off(A) is exactly 0 (the entries left are lost in rounding); the plot marks that sweep with
an arrow down to the bottom of the frame. It checks that the eigenvalues found agree with numpy.linalg.eigvalsh.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style


def off(A):
    return math.sqrt(float((A ** 2).sum() - (np.diag(A) ** 2).sum()))


def rotate(A, p, q):
    if A[p, q] == 0:
        return
    theta = (A[q, q] - A[p, p]) / (2 * A[p, q])
    t = math.copysign(1, theta) / (abs(theta) + math.sqrt(theta * theta + 1))
    c = 1 / math.sqrt(t * t + 1)
    s = t * c
    J = np.eye(len(A))
    J[p, p] = J[q, q] = c
    J[p, q], J[q, p] = s, -s
    A[:] = J.T @ A @ J
    A[p, q] = A[q, p] = 0.0


def history(n, seed):
    rng = np.random.default_rng(seed)
    M = rng.uniform(-1, 1, (n, n))
    A = (M + M.T) / 2
    want = np.linalg.eigvalsh(A)
    o0, out = off(A), [1.0]
    while out[-1] > 1e-14 and len(out) < 20:
        for p in range(n - 1):
            for q in range(p + 1, n):
                rotate(A, p, q)
        out.append(off(A) / o0)
    assert np.allclose(np.sort(np.diag(A)), want, atol=1e-12)
    return out


H10, H50 = history(10, 10), history(50, 50)
assert len(H10) == 7 and len(H50) == 8 and H10[-1] == 0 == H50[-1] and min(H10[-2], H50[-2]) > 1e-8
ALT = ("Two falling curves of log10 of the off-diagonal size against the sweep number, for orders 10 and 50. Both "
       "fall slowly at first and then drop fast: order 10 is near 1e-6 after 5 sweeps and order 50 near 1e-5 after "
       "6, and dotted arrows show that the next sweep goes below 1e-8.")


@figure("a1-jacobi-sweeps", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def sweeps(c):
    xmax = max(len(H10), len(H50)) - 1
    lo = -8
    c.axes(0, xmax, lo, 0, xlabel=r"\mathrm{sweep}", ylabel=r"\log_{10}\,\mathrm{off}", origin=(0, lo),
           xticks=list(range(0, xmax + 1)), yticks=list(range(lo, 1, 2)), grid=True)
    for h, col, dash, name in ((H10, "muted", "dashed", "n = 10"), (H50, "accent", "solid", "n = 50")):
        pts = [(k, math.log10(v)) for k, v in enumerate(h) if v > 0]
        c.path(pts, color=col, width=style.VECTOR if col == "accent" else style.CTRL * 1.6, dash=dash)
        for p in pts:
            c.point(p, color=col, r=1.2)
        c.arrow(pts[-1], (len(h) - 1, lo), color=col, width=style.CTRL, dash="dotted")
        c.label(pts[-1], name, pos="left", color=col)
