"""N13, Chapter 8, fig:hhs-div-curl. The fields E = (d2 u, -d1 u) and B = grad v for u = x1 exp(-|x|^2/2), v = x2 exp(-|x|^2/2).

The level line u = c is x2^2 = 2 log(x1/c) - x1^2. The program checks E.B = (|x|^2 - 1) exp(-|x|^2) at the points with arrows, and
that the integral of E.B over the unit disc is -pi/e and over the outside pi/e.
"""

import math

from mhb.figlib import FULL, figure


def fields(x, y):
    w = math.exp(-(x * x + y * y) / 2)
    return (-x * y * w, -(1 - x * x) * w), (-x * y * w, (1 - y * y) * w)


AT = [(r * math.cos(t), r * math.sin(t)) for r, t0 in ((0.82, 45), (1.6, 22.5)) for t in
      (math.radians(t0 + k * (90 if r < 1 else 45)) for k in range(4 if r < 1 else 8))]
for x, y in AT:
    e, b = fields(x, y)
    s = x * x + y * y
    assert abs(e[0] * b[0] + e[1] * b[1] - (s - 1) * math.exp(-s)) < 1e-12


def radial(a, b, n=20000):
    h = (b - a) / n
    return sum((r * r - 1) * math.exp(-r * r) * 2 * math.pi * r for r in (a + (i + 0.5) * h for i in range(n))) * h


assert abs(radial(0, 1) + math.pi / math.e) < 1e-6 and abs(radial(1, 9) - math.pi / math.e) < 1e-6


def bisect(f, a, b):
    s = f(a) > 0
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if (f(m) > 0) == s else (a, m)
    return (a + b) / 2


def level(c):
    f = lambda t: math.log(t / c) - t * t / 2
    a, b = bisect(f, 1e-9, 1), bisect(f, 1, 9)
    xs = [(a + b) / 2 - (b - a) / 2 * math.cos(math.pi * i / 60) for i in range(61)]
    up = [(x, math.sqrt(max(2 * f(x), 0))) for x in xs]
    return up + [(x, -y) for x, y in reversed(up[1:-1])]


ALT = ("Left: closed solid curves to the left and to the right of the vertical axis, and closed dashed curves above and below the "
       "horizontal axis. Right: a gray unit disc. At four points in it and at eight points outside stand two arrows; in the disc "
       "they make obtuse angles, and outside acute angles.")
E_ = 2.35


@figure("n13-hhs-div-curl", size=(FULL * 0.95, 2.45), panels=2, share=True, aspect="equal", alt=ALT)
def divcurl(left, right):
    for c in (left, right):
        c.view(-E_, E_, -E_, E_)
    for c in (0.15, 0.25, 0.35, 0.45, 0.55):
        pts = level(c)
        assert all(abs(abs(x) * math.exp(-(x * x + y * y) / 2) - c) < 1e-6 for x, y in pts)
        for s in (1, -1):
            left.path([(s * x, y) for x, y in pts], color="accent", width=1.0, closed=True)
            left.path([(y, s * x) for x, y in pts], color="ink", width=0.7, dash="dashed", closed=True)
    circle = [(math.cos(2 * math.pi * k / 120), math.sin(2 * math.pi * k / 120)) for k in range(120)]
    right.region(circle, color="ink", k=0.86)
    right.polygon(circle, color="ink", width=0.7)
    for x, y in AT:
        for v, color, width in zip(fields(x, y), ("accent", "ink"), (1.6, 0.8)):
            n = math.hypot(*v)
            right.arrow((x, y), (x + 0.5 * v[0] / n, y + 0.5 * v[1] / n), color=color, width=width)
    right.label((0, 0), r"E \cdot B < 0", pos="center", size="scriptsize")
    right.label((0, 2.1), r"E \cdot B > 0", pos="center", size="scriptsize")
    left.caption = "level lines of $u$ and $v$"
    right.caption = "directions of $E$ and $B$"
