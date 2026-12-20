"""C4, Chapter 8, fig:qnwt-bfgs. BFGS learns the Hessian of a quadratic in two steps.

On f(x) = x^T A x / 2 with A = [[6, 2], [2, 3]] (eigenvalues 7 and 2), BFGS starts at x_0 = (1, 1.5) with B_0 = I
and takes exact line search steps t_k = -g_k^T p_k / p_k^T A p_k. The update eq:qnwt-bfgs-b gives B_1 with the
eigenvalues 0.985 and 6.978 and then B_2 = A (to 1e-15 here; the program asserts 1e-10), and x_2 = 0. The figure
draws the ellipses z^T B_k z = 1 for k = 0, 1, 2 (B_0 = I gives the unit circle). By the secant equation
B_1 s_0 = y_0 = A s_0, the ellipses of B_1 and A meet on the line of s_0; the program checks this too."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

A = np.array([[6.0, 2.0], [2.0, 3.0]])
x = np.array([1.0, 1.5])
B = np.eye(2)
Bs, S = [B], []
for k in range(2):
    g = A @ x
    p = -np.linalg.solve(B, g)
    t = -(g @ p) / (p @ A @ p)            # exact line search on the quadratic
    s = t * p
    y = A @ s
    assert s @ y > 0
    B = B - np.outer(B @ s, B @ s) / (s @ B @ s) + np.outer(y, y) / (y @ s)
    assert np.allclose(B @ s, y)          # the secant equation
    x = x + s
    Bs.append(B)
    S.append(s)
assert np.abs(Bs[2] - A).max() < 1e-10 and np.linalg.norm(x) < 1e-12
assert np.allclose(np.linalg.eigvalsh(Bs[1]), [0.98460, 6.97760], atol=1e-5)
U = S[0] / math.sqrt(S[0] @ A @ S[0])    # on the line of s_0, both ellipses pass through +-U
assert abs(U @ Bs[1] @ U - 1) < 1e-12 and abs(U @ A @ U - 1) < 1e-12


def ellipse(M, n=240):
    lam, Q = np.linalg.eigh(M)
    pts = []
    for j in range(n):
        a = 2 * math.pi * j / n
        z = Q @ np.array([math.cos(a) / math.sqrt(lam[0]), math.sin(a) / math.sqrt(lam[1])])
        assert abs(z @ M @ z - 1) < 1e-12
        pts.append(z)
    return pts


ALT = ("Three closed curves around the origin. The unit circle is the ellipse of B_0 = I. A long thin ellipse, "
       "tilted down to the right, is the ellipse of B_1; it reaches almost to the circle in one direction and is "
       "thin in the other. A smaller tilted ellipse is the ellipse of A, which equals B_2. A dashed line along "
       "the first step s_0 passes through two points where the ellipses of B_1 and A meet.")


@figure("c4-qnwt-bfgs", size=(WIDE, 2.6), alt=ALT)
def bfgs(c):
    c.view(-1.35, 1.35, -1.15, 1.15)
    c.axes(-1.2, 1.2, -1.05, 1.05, xlabel="z_1", ylabel="z_2", xticks=(), yticks=(), zero="")
    c.line((0, 0), S[0], color="muted", width=0.6, dash="dashed")
    c.polygon(ellipse(Bs[0]), color="muted", width=0.8)
    c.polygon(ellipse(Bs[1]), color="series1", width=1.0)
    c.polygon(ellipse(A), color="series2", width=1.3)
    for z in (U, -U):
        c.point(z, color="ink", r=1.4)
    c.label((math.cos(2.8), math.sin(2.8)), "B_0 = I", pos="left", color="muted", halo=True)
    e1 = ellipse(Bs[1])
    far = max(e1, key=lambda z: z[0] - z[1])
    c.label(far, "B_1", pos="right", color="series1", halo=True)
    c.label((-0.1, 0.3), "B_2 = A", pos="center", color="series2", halo=True)
    c.label(1.5 * U, "s_0", pos="left", color="muted", halo=True)
