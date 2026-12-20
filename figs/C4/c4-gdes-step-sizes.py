"""C4, Chapter 6, fig:gdes-step-sizes. Gradient descent with four fixed steps on f(x, y) = (x^2 + 10 y^2)/2.

Here mu = 1 and L = 10. From (10, 1) the step t multiplies x by 1 - t and y by 1 - 10 t, so x_k = 10 (1 - t)^k and
y_k = (1 - 10 t)^k. For t = 0.5/L the factors are 0.95 and 0.5; for t = 1/L they are 0.9 and 0: y is gone after one
step; for t = 2/L they are 0.8 and -1: y jumps between 1 and -1 for ever and f tends to 5; for t = 2.1/L they are 0.79
and -1.1, and the iterates leave the picture. Each panel shows x_0, ..., x_12 and the level
sets f = 55, 20, 5 and 1. The program checks the values of f at k = 200 against TestStepSizes in
examples/C4/gradient."""

import math

from mhb.figlib import FULL, figure

L = 10.0
STEPS = (0.05, 0.1, 0.2, 0.21)
NAMES = (r"$t = 0.5/L$", r"$t = 1/L$", r"$t = 2/L$", r"$t = 2.1/L$")
LEVELS = (55, 20, 5, 1)
X0, X1, Y0, Y1 = -1.5, 11.5, -3.6, 3.6
N = 160


def inside(p):
    return X0 <= p[0] <= X1 and Y0 <= p[1] <= Y1


def f(p):
    return (p[0] ** 2 + L * p[1] ** 2) / 2


def run(t, n):
    p, out = (10.0, 1.0), [(10.0, 1.0)]
    for _ in range(n):
        p = (p[0] - t * p[0], p[1] - t * L * p[1])
        out.append(p)
    return out


f200 = [f(run(t, 200)[-1]) for t in STEPS]
assert f200[0] < 1e-3 and f200[1] < 1e-8 and abs(f200[2] - 5) < 1e-8 and f200[3] > 1e3
assert all(abs(q[1]) < 1e-15 for q in run(0.1, 5)[1:])
assert all(inside(p) for t in STEPS for p in run(t, 12)) and not inside(run(0.21, 14)[-1])


def ellipse(c):
    a, b = math.sqrt(2 * c), math.sqrt(2 * c / L)
    return [(a * math.cos(2 * math.pi * i / N), b * math.sin(2 * math.pi * i / N)) for i in range(N)]


ALT = ("Four panels in two rows, each with nested flat ellipses centred at the origin and a path of points that "
       "starts at (10, 1). In the first the path creeps toward the centre along a smooth curve. In the second it drops "
       "to the long axis in one step and then moves along it. In the third it jumps up and down between the heights "
       "1 and -1 while it moves left. In the fourth the jumps grow and reach the top and bottom of the panel.")


@figure("c4-gdes-step-sizes", size=(FULL, 3.2), panels=4, cols=2, alt=ALT)
def step_sizes(*cs):
    for c, t, name in zip(cs, STEPS, NAMES):
        c.view(X0, X1, Y0, Y1)
        c.segment((X0, 0), (X1, 0), color="muted", width=0.4)
        c.segment((0, Y0), (0, Y1), color="muted", width=0.4)
        for lv in LEVELS:
            c.polygon(ellipse(lv), color="light", width=0.6)
        pts = run(t, 12)
        c.polyline(pts, color="accent", width=0.7)
        for p in pts:
            c.point(p, color="accent", r=1.1)
        c.point((0, 0), color="ink", r=1.3)
        c.caption = name
