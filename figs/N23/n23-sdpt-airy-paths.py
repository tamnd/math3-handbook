"""N23, Chapter 6, fig:sdpt-airy-paths. Paths of steepest descent for Ai(x) and Ai(-x) in the plane of t/sqrt(x).

For Ai(x) the exponent is a multiple of f = t^3/3 - t with the saddle points 1 and -1. The path is a^2 - b^2/3 = 1, a > 0.
For Ai(-x) it is f = t^3/3 + t with the saddle points i and -i, and Im f = 2/3 gives a = (b - 1) sqrt((b + 2)/(3b)) for
b > 0. The program checks that Im f is constant on the paths and that Re f falls on both sides of the saddle points.
"""

import math

from mhb.figlib import FULL, figure, tint

T = 3.0


def first(b):
    return complex(math.sqrt(1 + b * b / 3), b)


def second(b):
    return complex((b - 1) * math.sqrt((b + 2) / (3 * b)), b)


def f(t, s):
    return t**3 / 3 + s * t


for _k in range(1, 300):
    _b = _k / 100
    assert abs(f(first(_b), -1).imag) < 1e-12 and f(first(_b), -1).real < f(first(_b - 0.01), -1).real
    assert abs(f(second(_b), 1).imag - 2 / 3) < 1e-12
    _next = f(second(_b + 0.01), 1).real - f(second(_b), 1).real
    assert _next > 0 if _b < 0.995 else _next < 0
assert abs(f(second(1.0), 1).real) < 1e-15


def at(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


def xy(z):
    return (z.real, z.imag)


ALT = ("Two planes, each with three shaded sectors: to the upper right, to the lower right, and around the negative axis. "
       "Left: a curve with arrows comes from the lower right sector, crosses the positive axis at 1 at a right angle and "
       "goes into the upper right sector. The dot at -1 is not on it. Right: one curve comes from the lower right sector "
       "through -i and goes to the left close to the axis. A second one comes back from the left and goes up through i into the "
       "upper right sector.")


@figure("n23-sdpt-airy-paths", size=(FULL, 2.7), alt=ALT, panels=2)
def paths(left, right):
    for c in (left, right):
        c.view(-T, T, -T, T)
        for m in (60, -60, 180):
            c.path([(0, 0)] + [at(T, m - 30 + k) for k in range(0, 61, 2)], color=None, closed=True, fill=tint("muted", 0.8),
                   layer=1)
        c.arrow((-T, 0), (T, 0), color="muted", width=0.5)
        c.arrow((0, -T), (0, T), color="muted", width=0.5)
    bs = [2.5 * k / 100 for k in range(-100, 101)]
    left.path([xy(first(b)) for b in bs if b <= 0], color="series1", width=1.5)
    left.path([xy(first(b)) for b in bs if b >= 0], color="series1", width=1.5, arrow="->")
    left.arrow(xy(first(-1.5)), xy(first(-1.35)), color="series1", width=1.5)
    for p, name, pos in (((1, 0), "1", "below left"), ((-1, 0), "-1", "below")):
        left.point(p, color="ink", r=1.9)
        left.label(p, name, pos=pos, size="footnotesize", gap=4)
    cs = [0.107 * (2.55 / 0.107) ** (k / 160) for k in range(161)]
    up = [second(b) for b in cs]
    right.path([xy(z.conjugate()) for z in up[::-1]], color="series1", width=1.5, arrow="->")
    right.path([xy(z) for z in up], color="series2", width=1.5, arrow="->")
    right.arrow(xy(second(1.9).conjugate()), xy(second(1.78).conjugate()), color="series1", width=1.5)
    right.arrow(xy(second(0.5)), xy(second(0.55)), color="series2", width=1.5)
    for p, name, pos in (((0, 1), "i", "above left"), ((0, -1), "-i", "below left")):
        right.point(p, color="ink", r=1.9)
        right.label(p, name, pos=pos, size="footnotesize", gap=4)
