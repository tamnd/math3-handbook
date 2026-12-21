"""N4, Chapter 1, fig:foe-opening. The direction field of y' = y^2 - t and seven solutions.

At each point of a grid with the step 1/2 the figure draws a short segment of slope y^2 - t, of fixed length. The
solutions are computed by the classical Runge-Kutta method (alg:foe-rk4) with the step 1/400, forward and backward
from t = 0, and are cut where they leave the window. The middle solution starts at y(0) = c, where c is the value
that separates the solutions that blow up from those that fall into the funnel along y = -sqrt(t). The program finds
c by bisection and checks it against -Ai'(0)/Ai(0) = 0.729011..., the value that the Airy function gives
(@thm:foe-riccati-linear turns the equation into u'' = t u). It checks that a solution above c passes y = 3 before
t = 2, and that the solutions below c end near -sqrt(t) at t = 6.
"""

import math

from mhb.figlib import WIDE, figure, style

T0, T1, Y0, Y1 = -2.0, 6.0, -3.0, 3.0
H = 1 / 400


def f(t, y):
    return y * y - t


def step(t, y, h):
    k1 = f(t, y)
    k2 = f(t + h / 2, y + h / 2 * k1)
    k3 = f(t + h / 2, y + h / 2 * k2)
    k4 = f(t + h, y + h * k3)
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def run(y0, t_end, h=H, lim=3.4):
    """The solution from y(0) = y0 to t_end (forward if t_end > 0), cut where |y| > lim."""
    n = int(round(abs(t_end) / h))
    h = math.copysign(h, t_end)
    t, y, pts = 0.0, y0, [(0.0, y0)]
    for k in range(n):
        y = step(t, y, h)
        t = (k + 1) * h
        if abs(y) > lim:
            pts.append((t, y))
            break
        pts.append((t, y))
    return pts


def blows(y0):
    """True if the solution from y(0) = y0 passes y = 3 before t = 8."""
    return run(y0, 8.0)[-1][1] > 3


lo, hi = 0.0, 2.0
for _ in range(40):
    mid = (lo + hi) / 2
    lo, hi = (lo, mid) if blows(mid) else (mid, hi)
C = (lo + hi) / 2
AI0 = 3 ** (-2 / 3) / math.gamma(2 / 3)
AIP0 = -(3 ** (-1 / 3)) / math.gamma(1 / 3)
assert abs(C + AIP0 / AI0) < 1e-6, C
assert run(1.0, 2.0)[-1][1] > 3
STARTS = (-2.0, -1.0, 0.0, 0.5, C, 1.0, 1.6)
for y0 in (-2.0, -1.0, 0.0, 0.5):
    tt, yy = run(y0, 6.0)[-1]
    assert abs(tt - 6) < 1e-9 and abs(yy + math.sqrt(6)) < 0.25, (y0, yy)

ALT = ("A grid of short segments whose slope at (t, y) is y squared minus t, with the parabola t = y squared "
       "dashed. Seven solution curves. The lower four bend down and then run along the lower half of the "
       "parabola. The middle curve, in the accent colour, follows the upper half of the parabola. The two top "
       "curves turn up steeply and leave the picture.")
H_IN = 2.9


@figure("n4-foe-opening", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def opening(c):
    c.view(T0 - 0.2, T1 + 0.6, Y0 - 0.2, Y1 + 0.4)
    c.axes(T0, T1, Y0, Y1, xlabel="t", ylabel="y", xticks=[-2, 2, 4, 6], yticks=[-3, -2, -1, 1, 2, 3], halo=True)
    half = 0.13
    for i in range(int(2 * T0), int(2 * T1) + 1):
        for j in range(int(2 * Y0), int(2 * Y1) + 1):
            t, y = i / 2, j / 2
            s = f(t, y)
            n = math.hypot(1, s * 0.75)
            dt, dy = half / n, half * s / n
            c.segment((t - dt, y - dy), (t + dt, y + dy), color="muted", width=style.CONSTR)
    c.curve([(y * y, y) for y in [k / 50 for k in range(-150, 151)] if y * y <= T1], color="muted",
            width=style.CTRL, dash="dashed")
    for y0 in STARTS:
        pts = run(y0, T0)[::-1] + run(y0, T1 if y0 != C else 4.6)[1:]
        pts = [p for p in pts if Y0 - 0.2 <= p[1] <= Y1 + 0.4]
        acc = y0 == C
        c.curve(pts, color="accent" if acc else "ink", width=style.CURVE if acc else style.VECTOR)
    c.label((5.2, -math.sqrt(5.2)), r"y = -\sqrt{t}", pos="below", color="muted", size="footnotesize", halo=True)
