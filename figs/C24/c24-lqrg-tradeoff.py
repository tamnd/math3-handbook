"""C24, Chapter 6, fig:lqrg-tradeoff. The double integrator under three optimal laws (Section 6.1).

The plant is x'' = u with the state (x, x') and the price of the integral of x^2 + rho u^2. For rho > 0 the optimal
law is u = Kx with K = (-rho^(-1/2), -sqrt(2) rho^(-1/4)) (ex:lqrg-double-are). The program checks these gains
against the values printed in the chapter, checks that K solves the algebraic Riccati equation, computes the motion
from x(0) = 1 at rest with the matrix exponential, checks it against Runge-Kutta steps, and checks that no label
box meets a curve. Panel (a) shows the place x(t), panel (b) the force u(t) = K x(t).
"""

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[0, 1], [0, 0]], dtype=float)
B = np.array([0, 1], dtype=float)
X0 = np.array([1.0, 0.0])
RHOS = [100, 1, 0.01]


def expm(M):
    """exp(M) by scaling, a Taylor sum of 30 terms, and squaring."""
    k = max(0, int(np.ceil(np.log2(max(np.abs(M).sum(axis=1).max(), 1e-300)))) + 1)
    S = M / 2 ** k
    E, term = np.eye(len(M)), np.eye(len(M))
    for j in range(1, 31):
        term = term @ S / j
        E = E + term
    for _ in range(k):
        E = E @ E
    return E


def gain(rho):
    return np.array([-rho ** -0.5, -np.sqrt(2) * rho ** -0.25])


assert np.allclose(gain(1), [-1, -1.414214], atol=1e-6)
assert np.allclose(gain(0.01), [-10, -4.472136], atol=1e-6)
assert np.allclose(gain(100), [-0.1, -0.447214], atol=1e-6)
for rho in RHOS:
    # P from K = -R^(-1) B^T P: p12 = -rho k1, p22 = -rho k2, and p11 = sqrt(2) rho^(1/4)
    k1, k2 = gain(rho)
    P = np.array([[np.sqrt(2) * rho ** 0.25, -rho * k1], [-rho * k1, -rho * k2]])
    Q = np.diag([1.0, 0.0])
    ric = A.T @ P + P @ A - np.outer(P @ B, B @ P) / rho + Q
    assert np.abs(ric).max() < 1e-9, rho
    assert np.all(np.linalg.eigvalsh(P) > 0)


def motion(rho, tend, n):
    K = gain(rho)
    F = A + np.outer(B, K)
    ts = np.linspace(0, tend, n + 1)
    X = np.array([expm(F * t) @ X0 for t in ts])
    h, x = ts[1], X0.copy()
    for i in range(n):
        k1 = F @ x
        k2 = F @ (x + h / 2 * k1)
        k3 = F @ (x + h / 2 * k2)
        k4 = F @ (x + h * k3)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if (i + 1) % 100 == 0:
            assert np.allclose(x, X[i + 1], atol=1e-8)
    return np.column_stack([ts, X[:, 0]]), np.column_stack([ts, X @ K])


XS, US = {}, {}
for rho in RHOS:
    XS[rho] = motion(rho, 15.0, 1500)[0]
    US[rho] = motion(rho, 6.0, 1200)[1]
for rho in RHOS:
    assert abs(US[rho][0, 1] + rho ** -0.5) < 1e-12
    assert XS[rho][:, 1].min() > -0.05
assert abs(US[0.01][:, 1].max() - 2.0787) < 1e-3

NAME = {100: r"\rho = 100", 1: r"\rho = 1", 0.01: r"\rho = 0.01"}
STYLE = {100: ("ink", 0.8, "dashed"), 1: ("ink", 0.8, "solid"), 0.01: ("accent", 1.2, "solid")}
# label boxes (x0, x1, y0, y1) in data units, with the text at their middle
XLAB = {100: (6.6, 9.6, 0.50, 0.62), 1: (2.6, 4.8, 0.2, 0.32), 0.01: (0.3, 3.3, -0.2, -0.08)}
ULAB = {1: (0.6, 1.8, -2.7, -1.7), 0.01: (0.6, 1.9, -6.6, -5.6)}


def clear(curves, box):
    x0, x1, y0, y1 = box
    for pts in curves.values():
        if ((pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (pts[:, 1] >= y0) & (pts[:, 1] <= y1)).any():
            return False
    return True


for rho in RHOS:
    assert clear(XS, XLAB[rho]), rho
    assert rho not in ULAB or clear(US, ULAB[rho]), rho

ALT = ("Two panels. Left: the place x against the time t from 0 to 15 for three prices. All curves start at 1. For "
       "rho = 0.01 the curve falls to 0 within about one unit of time, for rho = 1 within about four, and for "
       "rho = 100 it is dashed and comes near 0 only after about ten units. Right: the force u against t from 0 to "
       "6. For rho = 0.01 it starts at -10, rises to about 2 and dies out; for rho = 1 it starts at -1; for "
       "rho = 100 it is dashed, starts at -0.1 and lies almost on the axis.")


@figure("c24-lqrg-tradeoff", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def tradeoff(left, right):
    left.view(-1.2, 16.4, -0.3, 1.62)
    left.axes(0, 15, -0.2, 1.1, xlabel="", ylabel="x", xticks=[5, 10, 15], yticks=[0.5, 1], bare=("x15",),
              yticklabels=["0.5", "1"], origin=(0, 0), over=0.3)
    left.label((15.3, 0), "t", pos="right", gap=3)     # beside the arrow: the dashed curve passes below it
    for rho in RHOS:
        c, w, d = STYLE[rho]
        left.curve(XS[rho], color=c, width=w, dash=d)
        x0, x1, y0, y1 = XLAB[rho]
        left.label(((x0 + x1) / 2, (y0 + y1) / 2), NAME[rho], pos="center", color=c)
    right.view(-0.6, 6.7, -11.5, 3.2)
    right.axes(0, 6, -10.5, 2.6, xlabel="", ylabel="u", xticks=[2, 4, 6], yticks=[-10, -5, 2], bare=("x6",),
               yticklabels=["-10", "-5", "2"], origin=(0, 0), over=0.2)
    right.label((6.2, 0), "t", pos="right", gap=3)
    for rho in RHOS:
        c, w, d = STYLE[rho]
        right.curve(US[rho], color=c, width=w, dash=d)
        if rho not in ULAB:
            continue       # the force for rho = 100 stays near 0; panel (a) names the dashed line
        x0, x1, y0, y1 = ULAB[rho]
        right.label(((x0 + x1) / 2, (y0 + y1) / 2), NAME[rho], pos="center", color=c)
