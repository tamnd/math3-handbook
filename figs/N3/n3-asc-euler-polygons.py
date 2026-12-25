"""N3, Chapter 10, fig:asc-euler-polygons.

The Euler polygons of y' = t - y^2, y(0) = 1 on [0, 3] with m = 2, 4, 8 and 16 steps, and the solution. At t = 3
the polygons end at 1.375, 1.559, 1.639 and 1.636, and the solution ends at 1.633. All of them have slopes at
most 5/4, so they form an equicontinuous family.

The method: the program computes the polygons by the Euler step, the solution by the Runge-Kutta method of order 4
with 3000 steps, and checks the end values and the slopes.
"""

from mhb.figlib import FULL, figure

MS = (2, 4, 8, 16)
COLS = ("series1", "series2", "series3", "series4")


def f(t, y):
    return t - y * y


def euler(m):
    h = 3 / m
    pts = [(0.0, 1.0)]
    for i in range(m):
        t, y = pts[-1]
        pts.append(((i + 1) * h, y + h * f(t, y)))
    return pts


def rk4(n):
    h, t, y = 3 / n, 0.0, 1.0
    pts = [(t, y)]
    for _ in range(n):
        k1 = f(t, y)
        k2 = f(t + h / 2, y + h / 2 * k1)
        k3 = f(t + h / 2, y + h / 2 * k2)
        k4 = f(t + h, y + h * k3)
        y += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
        pts.append((t, y))
    return pts


POLYS = [euler(m) for m in MS]
SOL = rk4(3000)
assert [round(p[-1][1], 3) for p in POLYS] == [1.375, 1.559, 1.639, 1.636]
assert round(SOL[-1][1], 3) == 1.633
for p in POLYS:
    assert all(abs(q[1] - r[1]) <= 1.25 * (q[0] - r[0]) + 1e-12 for r, q in zip(p, p[1:]))
ALT = ("Axes with t from 0 to 3 and y from about -0.5 to 2. A smooth curve starts at height 1, dips to about 0.8 "
       "near t = 0.6 and rises to about 1.63 at t = 3. Four broken lines start at the same point. The one with two "
       "segments is far from the curve, and the ones with 4, 8 and 16 segments come closer and closer to it.")


@figure("n3-asc-euler-polygons", size=(FULL * 0.62, 2.3), aspect="auto", alt=ALT)
def polygons(c):
    c.view(-0.3, 3.6, -0.7, 2.05)
    c.axes(0, 3.1, -0.6, 1.8, xlabel="t", ylabel="y", xticks=[1, 2, 3], yticks=[1], over=0.2)
    for p, col, m in zip(POLYS, COLS, MS):
        c.polyline(p, color=col, width=0.7)
        c.point(p[-1], r=1.1, color=col)
    c.curve(SOL, color="ink", width=1.0)
    # the names stand in the order of the end points, with equal steps, since three of the ends nearly meet
    for i, y in ((2, 1.81), (3, 1.66), (1, 1.51), (0, 1.36)):
        c.label((3, y), f"m = {MS[i]}", pos="right", size="scriptsize", color=COLS[i], gap=4)
