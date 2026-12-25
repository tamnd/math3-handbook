"""N4, Chapter 1, fig:foe-exact-levels. The solutions of the exact equation (2ty + 1) + (t^2 + 3y^2) y' = 0.

The potential is F(t, y) = t^2 y + t + y^3 (@ex:foe-exact-cubic). For each t the map y -> F(t, y) is strictly
increasing, so each level set F = C is the graph of a function y_C(t) on the whole line; the program finds y_C(t)
by bisection. It draws the levels C = -3, ..., 3 and the field of slopes -M/N in light grey, and the level C = 1
through (0, 1) in the accent. It checks that each level curve satisfies the equation: the central difference of
y_C equals -M/N to 1e-6.
"""

import math

from mhb.figlib import WIDE, figure, style

T0, T1, Y0, Y1 = -3.0, 3.0, -1.8, 1.8
LEVELS = (-3, -2, -1, 0, 1, 2, 3)


def F(t, y):
    return t * t * y + t + y ** 3


def slope(t, y):
    return -(2 * t * y + 1) / (t * t + 3 * y * y)


def level(cc):
    def y_of(t):
        lo, hi = -10.0, 10.0
        for _ in range(80):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if F(t, mid) < cc else (lo, mid)
        return (lo + hi) / 2
    return y_of


for cc in LEVELS:
    g = level(cc)
    for t in (-2.5, -1.0, 0.5, 2.0):
        y, d = g(t), 1e-5
        if t * t + 3 * y * y > 0.05:
            assert abs((g(t + d) - g(t - d)) / (2 * d) - slope(t, y)) < 1e-6, (cc, t)
assert abs(level(1)(0) - 1) < 1e-12

ALT = ("Seven curves, each the graph of a function over the whole t axis, on a background of short grey segments. "
       "The curves are the level curves of F(t, y) = t squared y plus t plus y cubed. The upper ones rise to a hump "
       "left of t = 0 and then fall to the t axis. The lower ones fall to a trough right of t = 0 and then climb "
       "back toward it. The middle one, through the origin, does both. The level through the point (0, 1) is in the "
       "accent colour.")
H_IN = 2.5


@figure("n4-foe-exact-levels", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def exact_levels(c):
    c.view(T0 - 0.2, T1 + 0.6, Y0 - 0.2, Y1 + 0.4)
    c.axes(T0, T1, Y0, Y1, xlabel="t", ylabel="y", xticks=[-3, -2, -1, 1, 2, 3], yticks=[-1, 1], halo=True)
    half = 0.1
    for i in range(-12, 13):
        for j in range(-7, 8):
            t, y = i / 4, j / 4
            if t * t + 3 * y * y < 0.2:
                continue
            s = slope(t, y)
            n = math.hypot(1, s)
            c.segment((t - half / n, y - half * s / n), (t + half / n, y + half * s / n), color="light",
                      width=style.CONSTR)
    for cc in LEVELS:
        c.function(level(cc), T0, T1, n=240, color="accent" if cc == 1 else "ink",
                   width=style.CURVE if cc == 1 else style.VECTOR)
    c.point((0, 1), color="accent")
    c.label((0, 1), r"(0, 1)", pos="above right", color="accent", size="footnotesize", halo=True)
