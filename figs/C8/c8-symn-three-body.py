"""C8, Chapter 5, fig:symn-three-body. The three bodies of ex:symn-three-bodies, seen along the z axis, 0 <= t <= 5.

The program asserts the constants P = (-3, 2, 1), M = (2, 0, 8), K = m X - t P = (3, 4, 1) and E = -1.51105 along the
motion, and that the center of mass moves on the line X(t) = K/6 + t P/6.
"""

import numpy as np
from symnkit import points, rk4

from mhb.figlib import figure, style

MS = np.array([3.0, 2.0, 1.0])
X0 = np.array([[0, 0, 0], [2, 1, 0], [-1, 2, 1]], float)
V0 = np.array([[0, 0, 0], [-1, 1, 0], [-1, 0, 1]], float)


def f(z):
    x, v = z.reshape(2, 3, 3)
    a = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = x[j] - x[i]
                a[i] += MS[j] * d / np.linalg.norm(d) ** 3
    return np.concatenate([v.ravel(), a.ravel()])


T1, N = 5.0, 2000
S = rk4(f, np.concatenate([X0.ravel(), V0.ravel()]), T1, N)
XC = []
for k in range(0, N + 1, 50):
    x, v = S[k].reshape(2, 3, 3)
    t = T1 * k / N
    P, L, X = MS @ v, sum(MS[i] * np.cross(x[i], v[i]) for i in range(3)), MS @ x
    E = sum(MS[i] * v[i] @ v[i] / 2 for i in range(3)) - sum(
        MS[i] * MS[j] / np.linalg.norm(x[i] - x[j]) for i in range(3) for j in range(i))
    assert np.max(np.abs(P - [-3, 2, 1])) < 1e-11 and np.max(np.abs(X - t * P - [3, 4, 1])) < 1e-11
    assert np.max(np.abs(L - [2, 0, 8])) < 1e-8 and abs(E + 1.51105) < 6e-6
    XC.append(X / 6)
XC = np.array(XC)
lo = min(S[:, [0, 3, 6]].min(), XC[:, 0].min()), min(S[:, [1, 4, 7]].min(), XC[:, 1].min())
hi = max(S[:, [0, 3, 6]].max(), XC[:, 0].max()), max(S[:, [1, 4, 7]].max(), XC[:, 1].max())
print("symn-three-body box", lo, hi)

ALT = ("Three curves in the plane that wind around each other and drift to the upper left. A dashed straight line "
       "runs through them, with short ticks at equal distances: the path of the center of mass. A dot marks the start "
       "of each curve.")


@figure("c8-symn-three-body", size=(4.8, 3.3), alt=ALT)
def three(c):
    c.view(lo[0] - 0.35, hi[0] + 0.35, lo[1] - 0.35, hi[1] + 0.35)
    for i in range(3):
        c.path(points(S[:, 3 * i:3 * i + 2]), color=f"series{i + 1}", width=style.CURVE, arrow="->")
    c.path([tuple(XC[0, :2]), tuple(XC[-1, :2])], color="ink", width=style.VECTOR, dash="dashed")
    n = np.array([2.0, 3.0]) / 13 ** 0.5 * 0.07
    for k in range(0, 41, 8):
        q = XC[k, :2]
        c.segment(tuple(q - n), tuple(q + n), color="ink", width=style.VECTOR)
    for i in range(3):
        c.point(tuple(X0[i, :2]), color=f"series{i + 1}", r=2.4)
        c.label(tuple(X0[i, :2]), str(i + 1), pos=("below", "right", "above")[i], color=f"series{i + 1}", gap=4)
