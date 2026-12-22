"""N13, Chapter 4, fig:hcz-riesz. The Riesz transform R_1 of the indicator function of the unit square.

By eq:hcz-square R_1 f(x) = (S(x_1 - 1) - S(x_1))/(2 pi) with S(a) = arsinh(x_2/|a|) + arsinh((1 - x_2)/|a|). The set R_1 f > c in
the right half-plane is cut into horizontal segments. On each line the program finds the largest value and then the two
end points by bisection.
"""

import math

from mhb.figlib import FULL, figure

LEVELS = (0.05, 0.1, 0.2, 0.4, 0.8)
X0, X1, Y0, Y1 = -1.0, 2.0, -1.0, 2.0


def R(x, y):
    def S(a):
        return math.asinh(y / abs(a)) + math.asinh((1 - y) / abs(a))
    return (S(x - 1) - S(x)) / (2 * math.pi)


assert abs(R(0.5, 0.5)) < 1e-15 and round(R(0.99, 0.5), 2) == 1.31
assert all(abs(R(x, y) + R(1 - x, y)) < 1e-12 for x, y in ((0.7, 0.3), (1.8, 1.1)))


def direct(x, y, n=600):
    """The integral of (x - y_1)/|x - y|^3 over the square, over 2 pi, by midpoints, for a point outside the square."""
    h = 1 / n
    return sum((x - (i + .5) * h) / math.hypot(x - (i + .5) * h, y - (j + .5) * h) ** 3
               for i in range(n) for j in range(n)) * h * h / (2 * math.pi)


assert abs(direct(1.5, 0.3) - R(1.5, 0.3)) < 1e-5


def peak(y):
    """A point x_1 > 1/2 with the largest value on the line at the height y."""
    if 0 < y < 1:
        return 1 + 1e-9
    a, b = 0.5, 3.0
    for _ in range(100):
        p, q = a + (b - a) / 3, b - (b - a) / 3
        if R(p, y) < R(q, y):
            a = p
        else:
            b = q
    return (a + b) / 2


def cross(c, y, lo, hi):
    """The point between lo (value below c) and hi (value above c) with the value c."""
    for _ in range(60):
        m = (lo + hi) / 2
        if R(m, y) > c:
            hi = m
        else:
            lo = m
    return (lo + hi) / 2


def region(c):
    def above(y):
        return R(peak(y), y) > c
    lo, hi = -6.0, -1e-9
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if above(m) else (m, hi)
    y0 = hi
    ys = [y0 + (1 - 2 * y0) * (1 - math.cos(math.pi * k / 120)) / 2 for k in range(1, 120)]
    left, right = [], []
    for y in ys:
        p = peak(y)
        left.append((cross(c, y, 0.5, p), y))
        right.append((cross(c, y, 60.0, p), y))
    path = [(peak(y0), y0)] + right + [(peak(y0), 1 - y0)] + left[::-1]
    return [(min(X1, x), min(Y1, max(Y0, y))) for x, y in path]


ALT = ("Two panels. Left: the plane with the outline of the unit square. Around its right side the values are positive and "
       "blue, darkest at the side, and around its left side they are negative and red. Right: a curve that goes to minus "
       "infinity at 0, rises through 0 at 1/2, goes to infinity at 1, and tends to 0 far away.")


@figure("n13-hcz-riesz", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="auto", ratios=(1, 1.25), alt=ALT)
def riesz(left, right):
    for c, k in zip(LEVELS, (0.88, 0.74, 0.56, 0.36, 0.12)):
        pts = region(c)
        left.region(pts, color="series1", k=k)
        left.region([(1 - x, y) for x, y in pts], color="series5", k=k)
    left.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=1.0)
    left.polygon([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], color="muted", width=0.6)
    left.caption = r"$R_1 f$ in the plane"
    T = 1.5
    right.axes(X0, X1, -T, T, xlabel="x_1", ylabel="", xticks=[-1, 1], yticks=[-1, 1], over=0.12, zero="",
               bare=("x-1", "x1"))
    right.label((-1, 0), "-1", pos="above", size="footnotesize", gap=2.5)
    right.label((1, 0), "1", pos="below right", size="footnotesize", gap=2.5)
    for x in (0, 1):
        right.segment((x, -T), (x, T), color="muted", width=0.7, dash="dashed")
    e = cross(T, 0.5, 0.5, 1)
    g = cross(T, 0.5, 2.0, 1 + 1e-9)
    n = 200

    def part(a, b, fa, fb):
        """Points on [a, b], dense near the ends that are marked."""
        us = [k / n for k in range(n + 1)]
        w = [(1 - math.cos(math.pi * u)) / 2 if fa and fb else (u ** 3 if fa else 1 - (1 - u) ** 3) for u in us]
        return [(a + (b - a) * t, R(a + (b - a) * t, 0.5)) for t in w]

    right.curve(part(1 - e, e, True, True), color="ink", width=1.2)
    right.curve(part(g, X1, True, False), color="ink", width=1.2)
    right.curve(part(X0, 1 - g, False, True), color="ink", width=1.2)
    right.caption = r"$R_1 f$ on the line $x_2 = \frac12$"
