"""C24, Chapter 6, fig:lqrg-riccati. The solution of the matrix Riccati equation for the double integrator (6.2).

The data are A = [[0, 1], [0, 0]], B = (0, 1), Q = diag(1, 0), R = 1, S = 0 and T = 10. The program integrates
eq:lqrg-riccati backward from t = 10 with Runge-Kutta steps, in the variable tau = T - t, and checks the values at
tau = 1, ..., 5 against a second run with half the step, the limit (sqrt 2, 1, sqrt 2) of ex:lqrg-two-laws, and that
no label box meets a curve.
"""

import numpy as np

from mhb.figlib import WIDE, figure

A = np.array([[0, 1], [0, 0]], dtype=float)
B = np.array([[0], [1]], dtype=float)
Q = np.diag([1.0, 0.0])
T = 10.0


def ric(P):
    return A.T @ P + P @ A - P @ B @ B.T @ P + Q


def path(n):
    h = T / n
    P, out = np.zeros((2, 2)), [np.zeros((2, 2))]
    for _ in range(n):
        k1 = ric(P)
        k2 = ric(P + h / 2 * k1)
        k3 = ric(P + h / 2 * k2)
        k4 = ric(P + h * k3)
        P = P + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(P)
    return np.array(out)       # out[i] = P at tau = i h, that is at t = T - i h


N = 4000
PS = path(N)
assert np.abs(path(2 * N)[::2] - PS).max() < 1e-10
# the values at tau = 1, ..., 5 (entries p11, p12, p22)
TAB = {1: (0.9537, 0.4666, 0.3091), 2: (1.2956, 0.9898, 1.2043), 3: (1.3188, 0.9699, 1.3881),
       4: (1.3813, 0.9752, 1.3926), 5: (1.4094, 0.9942, 1.4060)}
for tau, vals in TAB.items():
    P = PS[int(round(tau * N / T))]
    assert np.allclose([P[0, 0], P[0, 1], P[1, 1]], vals, atol=6e-5), (tau, P)
    assert abs(P[0, 1] - P[1, 0]) < 1e-12
LIM = np.array([[np.sqrt(2), 1], [1, np.sqrt(2)]])
assert np.abs(ric(LIM)).max() < 1e-12
assert np.abs(PS[-1] - LIM).max() < 1e-3           # at t = 0, far from the end
assert np.abs(PS[int(N / 2)] - LIM).max() < 1e-2   # at t = 5

TS = T - np.linspace(0, T, N + 1)
CURVES = {"11": np.column_stack([TS, PS[:, 0, 0]]), "12": np.column_stack([TS, PS[:, 0, 1]]),
          "22": np.column_stack([TS, PS[:, 1, 1]])}
STYLE = {"11": ("ink", 0.9, "solid"), "12": ("accent", 1.1, "solid"), "22": ("ink", 0.9, "dashed")}
# label boxes (x0, x1, y0, y1) in data units, with the text at their middle
LAB = {"p_{11}, p_{22}": (0.5, 2.9, 1.5, 1.68), "p_{12}": (0.9, 2.1, 0.8, 0.94), "p_{11}": (9.2, 9.9, 0.86, 1.0),
       "p_{22}": (8.1, 8.75, 0.2, 0.36)}
COLOR = {"p_{11}, p_{22}": "ink", "p_{12}": "accent", "p_{11}": "ink", "p_{22}": "ink"}


def clear(box):
    x0, x1, y0, y1 = box
    for pts in CURVES.values():
        if ((pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (pts[:, 1] >= y0) & (pts[:, 1] <= y1)).any():
            return False
    return True


for name, box in LAB.items():
    assert clear(box), name

ALT = ("The entries p11, p12 and p22 of P(t) against t from 0 to 10. From t = 0 to about t = 5 the entries are "
       "constant: p11 and p22 at about 1.41 and p12 at 1. Near t = 10 all three fall to 0; p11, drawn solid, falls "
       "last and fastest, p12 is the accent curve, and p22, dashed, falls first. One label names p11 and p22 "
       "above the level part, one names p12 below it, and near t = 9 the label p22 is on the left of the dashed "
       "curve and the label p11 is on the right of the solid curve.")


@figure("c24-lqrg-riccati", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def riccati(c):
    c.view(-1.0, 10.9, -0.22, 2.0)
    c.axes(0, 10, 0, 1.6, xlabel="t", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[0.5, 1, np.sqrt(2)],
           yticklabels=["0.5", "1", r"\sqrt2"], origin=(0, 0), over=0.3)
    for key, pts in CURVES.items():
        col, w, d = STYLE[key]
        c.curve(pts, color=col, width=w, dash=d)
    for name, (x0, x1, y0, y1) in LAB.items():
        c.label(((x0 + x1) / 2, (y0 + y1) / 2), name, pos="center", color=COLOR[name])
