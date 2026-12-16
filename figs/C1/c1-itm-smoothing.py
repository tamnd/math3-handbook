"""C1, Chapter 8, fig:itm-smoothing. Jacobi smooths the error.

The one-dimensional model problem with m = 63 (h = 1/64) and b = 0, started from the error
e_0 = sin(pi x) + 0.5 sin(10 pi x) + 0.4 sin(25 pi x). One Jacobi step multiplies the mode sin(k pi x) by
cos(k pi h). The program runs the Jacobi sweep x_j <- (x_{j-1} + x_{j+1})/2 and checks it against the factors
cos(k pi h)^s after s = 5 and s = 50 steps: the mode k = 25 has fallen below 0.01 after 5 steps, the mode k = 10
below 0.005 after 50, and the smooth mode k = 1 is still above 0.94."""

import math

import numpy as np

from mhb.figlib import FULL, figure

M = 63
H = 1 / (M + 1)
X = np.array([j * H for j in range(1, M + 1)])
MODES = ((1, 1.0), (10, 0.5), (25, 0.4))


def e0():
    return sum(a * np.sin(k * math.pi * X) for k, a in MODES)


def sweep(e):
    p = np.concatenate(([0.0], e, [0.0]))
    return (p[:-2] + p[2:]) / 2


E = {0: e0()}
e = E[0]
for s in range(1, 51):
    e = sweep(e)
    if s in (5, 50):
        E[s] = e
for s in (5, 50):
    want = sum(a * math.cos(k * math.pi * H) ** s * np.sin(k * math.pi * X) for k, a in MODES)
    assert np.allclose(E[s], want, atol=1e-12)
assert abs(math.cos(25 * math.pi * H)) ** 5 < 0.01 and math.cos(10 * math.pi * H) ** 50 < 0.005
assert math.cos(math.pi * H) ** 50 > 0.94

ALT = ("Three panels with the error plotted against x from 0 to 1. In panel (a), after 0 steps, the error is a "
       "hump with fast and medium wiggles on it. In panel (b), after 5 steps, the fast wiggle is gone and a smaller "
       "medium wiggle remains on the hump. In panel (c), after 50 steps, the error is a smooth hump, only a little "
       "lower than the hump of panel (a).")


@figure("c1-itm-smoothing", size=(FULL, 1.5), panels=3, aspect="auto", alt=ALT)
def smoothing(*cs):
    for c, s in zip(cs, (0, 5, 50)):
        c.segment((0, 0), (1, 0), color="muted", width=0.5)
        c.segment((0, -0.9), (0, 1.9), color="light", width=0.3)
        c.function(lambda x: math.sin(math.pi * x), 0, 1, n=100, color="light", width=0.6)
        pts = [(0.0, 0.0)] + list(zip(X.tolist(), E[s].tolist())) + [(1.0, 0.0)]
        c.polyline(pts, color="accent", width=0.9)
        c.caption = f"after {s} steps"
