"""C23, Chapter 2, fig:lvco-lyapunov. Level curves of the Lyapunov function
V(x, y) = x - x* - x* ln(x/x*) + y - y* - y* ln(y/y*), x* = y* = 2/3, of two competitors with a = b = 0.5 and
rho = 1, and the solution from (0.1, 0.9) of ex:lvco-velocity.

The program finds each level curve along 240 rays from E by bisection: V grows along each ray, without bound toward
the axes. It integrates the solution with the Runge-Kutta method of order four and the step 1/100, and checks that V
decreases along it, that V(1, 1) = 0.1260, and that the time derivative of V equals -(u^2 + uv + v^2) with
u = x - 2/3 and v = y - 2/3, as in ex:lvco-weights (with the weights 1, 1 and the factor 1/2 of the example).
"""

import math

from mhb.figlib import figure

S = 2 / 3
H = 0.01


def V(x, y):
    return x - S - S * math.log(x / S) + y - S - S * math.log(y / S)


def F(x, y):
    return (x * (1 - x - 0.5 * y), y * (1 - y - 0.5 * x))


def level(c, n=240):
    pts = []
    for k in range(n + 1):
        th = 2 * math.pi * k / n
        dx, dy = math.cos(th), math.sin(th)
        top = min(S / abs(dx) if dx < 0 else 9, S / abs(dy) if dy < 0 else 9) * (1 - 1e-12)
        lo, hi = 0.0, top
        for _ in range(60):
            mid = (lo + hi) / 2
            if V(S + mid * dx, S + mid * dy) < c:
                lo = mid
            else:
                hi = mid
        pts.append((S + lo * dx, S + lo * dy))
    return pts


def solve(p, tmax):
    x, y = p
    pts = [(x, y)]
    for _ in range(int(round(tmax / H))):
        k1 = F(x, y)
        k2 = F(x + H / 2 * k1[0], y + H / 2 * k1[1])
        k3 = F(x + H / 2 * k2[0], y + H / 2 * k2[1])
        k4 = F(x + H * k3[0], y + H * k3[1])
        x += H / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        y += H / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        pts.append((x, y))
    return pts


assert abs(V(1, 1) - 0.1260) < 5e-5
SOL = solve((0.1, 0.9), 20)
vs = [V(*p) for p in SOL]
assert all(b < a for a, b in zip(vs, vs[1:]))
for x, y in ((0.1, 0.9), (1.3, 0.2), (0.5, 1.7)):
    fx, fy = F(x, y)
    u, v = x - S, y - S
    dV = (1 - S / x) * fx + (1 - S / y) * fy
    assert abs(dV - (-(u * u + u * v + v * v))) < 1e-12, (x, y)
LEVELS = (0.04, 0.12, 0.3, vs[0])
assert abs(vs[0] - 0.7313) < 5e-5

ALT = ("Axes x across and y up, both from 0 to 2.4. Four closed curves around the point E = (2/3, 2/3), one "
       "inside the next, the outer ones pushed away from the axes. A solution curve starts at (0.1, 0.9) on the "
       "outer curve and runs inward across the others to E.")


@figure("c23-lvco-lyapunov", size=(3.2, 3.2), aspect="equal", alt=ALT)
def lyapunov(c):
    c.axes(0, 2.4, 0, 2.4, xlabel="x", ylabel="y", xticks=[0.5, 1, 1.5, 2], yticks=[0.5, 1, 1.5, 2], over=0.2)
    for lv in LEVELS:
        c.curve(level(lv), color="muted")
    c.curve(SOL[::4], color="accent")
    c.point(SOL[0])
    c.point((S, S), label="E", pos="below right")
