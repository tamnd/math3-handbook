"""C8, Chapter 3, fig:varp-discrete. The pendulum q'' = -sin q from q(0) = 0 to q(2) = 1.

The dots solve (q_{j+1} - 2 q_j + q_{j-1})/h^2 = -sin q_j with n = 10, h = 0.2, by Newton's method from the straight
line. The curve is the motion, found by shooting. The program asserts that the residual is 0 to 1e-12, that the
motion has the velocity 0.996148 at 0 and q(1) = 0.844485, and that the dots are within 0.002 of the motion.
"""

import math

import numpy as np
from varpkit import bisect, rk4

from mhb.figlib import figure, style

N, T = 10, 2.0
H = T / N
Q = np.linspace(0.0, 1.0, N + 1)


def residual(q):
    return (q[2:] - 2 * q[1:-1] + q[:-2]) / H ** 2 + np.sin(q[1:-1])


for _ in range(20):
    J = np.diag(-2 / H ** 2 + np.cos(Q[1:-1])) + (np.diag(np.ones(N - 2), 1) + np.diag(np.ones(N - 2), -1)) / H ** 2
    Q[1:-1] -= np.linalg.solve(J, residual(Q))
assert np.max(np.abs(residual(Q))) < 1e-12


def field(z):
    return np.array([z[1], -math.sin(z[0])])


V = bisect(lambda v: rk4(field, (0, v), T, 400)[-1, 0] - 1, 0.5, 1.9)
M = rk4(field, (0, V), T, 400)
assert abs(V - 0.996148) < 1e-6 and abs(M[200, 0] - 0.844485) < 1e-6
assert np.max(np.abs(M[::40, 0] - Q)) < 0.002

ALT = ("A curve rises from the origin, reaches its top a little above the height 1 and ends a little lower at the "
       "point (2, 1). Eleven dots at equal steps of time lie on it. A dashed straight segment joins the two ends "
       "below the curve.")


@figure("c8-varp-discrete", size=(4.6, 2.6), aspect="auto", alt=ALT)
def discrete(c):
    c.axes(0, 2.1, 0, 1.12, xlabel="t", ylabel="q", xticks=(1, 2), yticks=(1,), over=0.07, zero="")
    c.segment((0, 0), (2, 1), color="muted", width=style.CTRL, dash="dashed")
    c.curve([(T * k / 400, float(M[k, 0])) for k in range(0, 401, 4)])
    for j, q in enumerate(Q):
        c.point((j * H, float(q)), color="ink", r=1.8)
    c.text((1.0, 0.5), "first guess", pos="below right", size="footnotesize", gap=3)
