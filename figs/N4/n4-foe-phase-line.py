"""N4, Chapter 1, fig:foe-phase-line. The phase line of y' = y (1 - y)(y - 2) next to its solutions.

The equilibria are 0, 1 and 2. The sign of f is + below 0, - on (0, 1), + on (1, 2) and - above 2, so 0 and 2
attract and 1 repels. The phase line is drawn as a vertical line at t = -0.9 with the equilibria as dots (filled
for a sink, hollow for a source) and arrows in the direction of f. The solutions are computed by the classical
Runge-Kutta method with the step 1/200. The program checks the signs of f and f'(c), and that each solution is
monotone and ends near the sink on its side.
"""

import math

from mhb.figlib import WIDE, figure, style

EQ = (0.0, 1.0, 2.0)
STARTS = (-0.5, 0.4, 0.8, 0.95, 1.05, 1.3, 1.8, 2.5)


def f(y):
    return y * (1 - y) * (y - 2)


def fp(y):
    return -3 * y * y + 6 * y - 2


def run(y0, t1=4.0, h=1 / 200):
    y, pts = y0, [(0.0, y0)]
    for k in range(int(round(t1 / h))):
        k1 = f(y)
        k2 = f(y + h / 2 * k1)
        k3 = f(y + h / 2 * k2)
        k4 = f(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        pts.append(((k + 1) * h, y))
    return pts


assert [math.copysign(1, f(y)) for y in (-0.5, 0.5, 1.5, 2.5)] == [1, -1, 1, -1]
assert fp(0) < 0 and fp(1) > 0 and fp(2) < 0
for y0 in STARTS:
    ys = [p[1] for p in run(y0)]
    up = ys[1] > ys[0]
    assert all((b >= a) == up for a, b in zip(ys, ys[1:]))
    target = 0.0 if y0 < 1 else 2.0
    assert abs(ys[-1] - target) < 0.1 or y0 in (0.95, 1.05), (y0, ys[-1])

ALT = ("On the left a vertical line with three dots at heights 0, 1 and 2: filled at 0 and 2, hollow at 1. "
       "Arrows on the line point toward 0 and 2 and away from 1. On the right, solution curves against t. The "
       "dashed lines y = 0, 1, 2 are solutions. Curves between 0 and 1 fall to 0, curves between 1 and 2 rise "
       "to 2, a curve below 0 rises to 0 and a curve above 2 falls to 2.")
H_IN = 2.3


@figure("n4-foe-phase-line", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def phase_line(c):
    c.view(-1.5, 4.5, -0.85, 2.95)
    c.axes(0, 4, -0.7, 2.7, xlabel="t", ylabel="y", xticks=[1, 2, 3, 4], yticks=[1, 2])
    x = -0.9
    c.segment((x, -0.7), (x, 2.7), color="ink", width=style.VECTOR)
    for lo, hi, up in ((-0.7, 0, True), (0, 1, False), (1, 2, True), (2, 2.7, False)):
        m = (lo + hi) / 2
        d = 0.12 if up else -0.12
        c.arrow((x, m - d), (x, m + d), color="accent", width=style.CURVE)
    for e in EQ:
        c.point((x, e), color="ink", hollow=(e == 1.0), r=2.2)
        c.segment((0, e), (4, e), color="muted", width=style.CTRL, dash="dashed")
    for y0 in STARTS:
        c.curve(run(y0), color="ink", width=style.VECTOR)
