"""N10, Chapter 3, fig:stm-center. Solutions of x' = xy, y' = -y - x^2 near the origin (ex:stm-center-reduction).

The program checks that h(x) = -x^2 - 2x^4 solves the invariance equation h'(x) x h(x) = -h(x) - x^2 up to the
residual 12 x^6 + 16 x^8, and integrates the system by RK4 with the step 0.002 from ten starting points on the edge of
the window. It checks that every solution is within 0.01 of the graph of h from the time 8 on, where |x| decreases,
and that the solution
from (0.5, 0.4) has x(t) sqrt(2t) within 0.03 of 1 at t = 1000, the decay of the reduced equation x' = -x^3 - 2x^5.
The graph of h on |x| <= 0.4 is drawn (accent) with the solutions (grey) and dots at the times 0, 1, 2, 4, 8, 16, 32.
"""

import math

import numpy as np

from mhb.figlib import figure, style

STEP = 0.002
TIMES = [0, 1, 2, 4, 8, 16, 32]
X0, X1, Y0, Y1 = -0.62, 0.62, -0.6, 0.45


def F(z):
    x, y = z
    return np.array([x * y, -y - x * x])


def solve(z, T):
    z = np.array(z, float)
    out = [z.copy()]
    for _ in range(round(T / STEP)):
        k1 = F(z)
        k2 = F(z + STEP / 2 * k1)
        k3 = F(z + STEP / 2 * k2)
        k4 = F(z + STEP * k3)
        z = z + STEP / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(z.copy())
    return np.array(out)


def h(x):
    return -x * x - 2 * x ** 4


def dh(x):
    return -2 * x - 8 * x ** 3


for x in np.linspace(-0.6, 0.6, 61):
    r = dh(x) * x * h(x) + h(x) + x * x
    assert abs(r - (12 * x ** 6 + 16 * x ** 8)) < 1e-12

STARTS = [(0.5, 0.4), (0.25, 0.4), (0.12, 0.4), (0.5, -0.55), (0.2, -0.55)]
STARTS += [(-x, y) for x, y in STARTS]
SOL = [solve(z, 32) for z in STARTS]
for S in SOL:
    late = S[round(8 / STEP):]
    assert np.max(np.abs(late[:, 1] - h(late[:, 0]))) < 0.01
    assert np.all(np.diff(np.abs(late[:, 0])) <= 0)
    assert X0 <= S[:, 0].min() and S[:, 0].max() <= X1 and Y0 <= S[:, 1].min() and S[:, 1].max() <= Y1

LONG = solve((0.5, 0.4), 1000)
assert abs(LONG[-1, 0] * math.sqrt(2 * 1000) - 1) < 0.03


def thin(S, d=0.006):
    out = [tuple(S[0])]
    for z in S[1:]:
        if math.dist(z, out[-1]) >= d:
            out.append(tuple(z))
    return out


ALT = ("A small window around the origin with a downward parabola-like curve through the origin in the accent "
       "colour. Grey solution curves start at the top and bottom edges, drop or rise steeply onto the curve, and "
       "then run along it into the origin. Dots on each solution crowd together as they approach the origin.")


@figure("n10-stm-center", size=(3.3, 3.0), aspect="auto", alt=ALT)
def center(c):
    c.axes(X0, X1, Y0, Y1, xticks=[-0.4, 0.4], yticks=[-0.4, -0.2, 0.2, 0.4], over=0.05)
    for S in SOL:
        c.path(thin(S), color="muted", width=style.VECTOR)
    c.function(h, -0.4, 0.4, color="accent", width=style.CURVE)
    for S in SOL:
        for t in TIMES:
            c.point(tuple(S[round(t / STEP)]), r=1.1, color="muted")
    c.point((0, 0), r=1.6)
