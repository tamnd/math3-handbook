"""C24, Chapter 2, fig:ctrb-tube. Local controllability of the pendulum along a swing (Corollary cor:ctrb-local).

The system is x_1' = x_2, x_2' = -sin x_1 + u from (1, 0) on [0, T] with T = 2. The swing x_bar has u = 0. Along it
the linearization has A(t) = [[0, 1], [-cos x_bar_1, 0]] and B = (0, 1). The program integrates x_bar and the
principal matrix Phi(t, 0) with Runge-Kutta steps, forms Phi(T, s) = Phi(T, 0) Phi(s, 0)^{-1}, the Gramian M and
the controls v_i(s) = B^T Phi(T, s)^T M^{-1} e_i of the proof, and the endpoint map F(c) of the control
c_1 v_1 + c_2 v_2. It checks that M is positive definite, that (F(c) - x_bar(T)) / |c| is near c / |c| for small c
(so DF(0) = I), and that the ends for |c| = 0.05 and 0.1 form closed curves that wind once around x_bar(T).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T, N = 2.0, 1000
H = T / N
S = np.linspace(0, T, 2 * N + 1)


def rhs(x, u):
    return np.array([x[1], -math.sin(x[0]) + u])


def swing(u):
    """RK4 with u given at the 2N + 1 half steps; returns the states at the N + 1 steps."""
    x, out = np.array([1.0, 0.0]), [np.array([1.0, 0.0])]
    for k in range(N):
        u0, um, u1 = u[2 * k], u[2 * k + 1], u[2 * k + 2]
        k1 = rhs(x, u0)
        k2 = rhs(x + H / 2 * k1, um)
        k3 = rhs(x + H / 2 * k2, um)
        k4 = rhs(x + H * k3, u1)
        x = x + H / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(x)
    return np.array(out)


def principal():
    """x_bar and Phi(t, 0) at the 2N + 1 half steps, by RK4 with the step H / 2 on the joint system."""
    h = H / 2
    y = np.array([1.0, 0.0, 1.0, 0.0, 0.0, 1.0])

    def f(y):
        c = math.cos(y[0])
        P = y[2:].reshape(2, 2)
        dP = np.array([[0.0, 1.0], [-c, 0.0]]) @ P
        return np.concatenate([[y[1], -math.sin(y[0])], dP.ravel()])

    out = [y]
    for _ in range(2 * N):
        k1 = f(y)
        k2 = f(y + h / 2 * k1)
        k3 = f(y + h / 2 * k2)
        k4 = f(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(y)
    out = np.array(out)
    return out[:, :2], out[:, 2:].reshape(-1, 2, 2)


XS, PHI = principal()
PT = PHI[-1]
G = np.array([PT @ np.linalg.inv(P) @ np.array([0.0, 1.0]) for P in PHI])  # Phi(T, s) B at the half steps
WTS = np.ones(2 * N + 1)
WTS[1:-1:2], WTS[2:-1:2] = 4, 2
M = sum(w * np.outer(g, g) for w, g in zip(WTS, G)) * (H / 2) / 3
assert np.all(np.linalg.eigvalsh(M) > 0.05)
V = G @ np.linalg.inv(M)  # row k holds (v_1(s_k), v_2(s_k))
XBAR = swing(np.zeros(2 * N + 1))
assert np.allclose(XBAR[-1], XS[-1], atol=1e-9)


def end(c):
    return swing(V @ np.asarray(c))[-1]


for c in ((1e-3, 0), (0, 1e-3)):
    d = (end(c) - XBAR[-1]) / 1e-3
    assert np.allclose(d, np.array(c) / 1e-3, atol=2e-3)
ANG = np.linspace(0, 2 * math.pi, 37)
RINGS = {r: np.array([end((r * math.cos(a), r * math.sin(a))) for a in ANG]) for r in (0.05, 0.1)}
for r, ring in RINGS.items():
    rel = ring - XBAR[-1]
    turn = np.unwrap(np.arctan2(rel[:, 1], rel[:, 0]))
    assert abs(turn[-1] - turn[0] - 2 * math.pi) < 1e-6 and np.all(np.linalg.norm(rel, axis=1) > 0.5 * r)
NEAR = [swing(V @ np.array(c)) for c in ((0.1, 0), (-0.1, 0), (0, 0.1), (0, -0.1))]
XT = XBAR[-1]

ALT = ("Two panels. Left: the phase plane of the pendulum with x_1 across and x_2 up. A curve starts at the point "
       "(1, 0) and bends down and to the left to its end near (-0.31, -0.91); four nearby curves start at the same "
       "point and end at four points around this end. Right: an enlarged view near the end point, with two closed "
       "curves around it, an inner one for |c| = 0.05 and an outer one for |c| = 0.1.")


@figure("c24-ctrb-tube", size=(FULL, 2.3), panels=2, share=False, aspect="equal", alt=ALT)
def tube(left, right):
    left.view(-0.9, 1.3, -1.25, 0.35)
    left.axes(-0.8, 1.2, -1.15, 0.25, xlabel="x_1", ylabel="x_2", xticks=[1], yticks=[], over=0.1, bare=("x1",))
    for path in NEAR:
        left.curve(path, color="ink", width=0.5)
    left.curve(XBAR, color="accent")
    left.point((1.0, 0.0), label="1", pos="above")
    left.point(XT, color="accent")
    left.label((XT[0] - 0.1, XT[1]), r"\bar x(2)", pos="left", gap=3, color="accent")
    right.view(XT[0] - 0.19, XT[0] + 0.19, XT[1] - 0.17, XT[1] + 0.17)
    for r, ring in RINGS.items():
        right.curve(ring, color="accent" if r == 0.1 else "ink", width=0.8)
    right.point(XT, color="accent", label=r"\bar x(2)", pos="below")
    right.label((XT[0], XT[1] - 0.075), "|c| = 0.05", pos="center")
    right.label((XT[0] + 0.071, XT[1] + 0.071), "|c| = 0.1", pos="above right", gap=2, color="accent")
