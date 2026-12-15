"""F1, Chapter 8, fig:bezout-line. The integer points on a line ax + by = c.

(a) The line 3x + 5y = 1 passes through the integer points (-3, 2), (2, -1) and (7, -4), one step (5, -3) apart.
(b) A closer view near the origin. The line 4x + 6y = 1 passes through no integer point: 4x + 6y is even for all
integers x and y. The parallel line 4x + 6y = 2 (dashed) passes through the hollow points, one step (3, -2) apart. The method: the program lists the integer
points in the window on each line, and checks that 4x + 6y = 1 has none and that each list is one arithmetic
progression with step (b, -a)/gcd(a, b).
"""

import math

from mhb.figlib import FULL, figure

X0, X1, Y0, Y1 = -4, 8, -5, 3


def on(a, b, c):
    return [(x, y) for x in range(X0, X1 + 1) for y in range(Y0, Y1 + 1) if a * x + b * y == c]


P1 = on(3, 5, 1)
P2 = on(4, 6, 2)
assert P1 == [(-3, 2), (2, -1), (7, -4)]
assert P2 == [(-4, 3), (-1, 1), (2, -1), (5, -3), (8, -5)]
assert on(4, 6, 1) == []
for pts, (a, b) in ((P1, (3, 5)), (P2, (4, 6))):
    g = math.gcd(a, b)
    assert all((q[0] - p[0], q[1] - p[1]) == (b // g, -a // g) for p, q in zip(pts, pts[1:]))

ALT = ("Two grids of integer points. In the first, the line 3x + 5y = 1 passes through the marked points (-3, 2), "
       "(2, -1) and (7, -4). In the second, a closer view, the line 4x + 6y = 1 passes between the points and meets "
       "none of them; the dashed parallel line 4x + 6y = 2 passes through the hollow points (-1, 1) and (2, -1).")


def grid(c, x0, x1, y0, y1):
    c.view(x0 - 0.4, x1 + 0.4, y0 - 0.4, y1 + 0.4)
    c.path([(x0 - 0.4, 0), (x1 + 0.4, 0)], color="muted", width=0.4)
    c.path([(0, y0 - 0.4), (0, y1 + 0.4)], color="muted", width=0.4)
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            c.point((x, y), color="muted", r=0.8)


def line(c, a, b, k, x0, x1, **kw):
    c.path([(x, (k - a * x) / b) for x in (x0 - 0.4, x1 + 0.4)], **kw)


@figure("f1-bezout-line", size=(FULL, 1.95), panels=2, share=False, ratios=(1.3, 1.0), alt=ALT)
def bezout(a, b):
    grid(a, X0, X1, Y0, Y1)
    line(a, 3, 5, 1, X0, X1, color="accent", width=1.1)
    for p in P1:
        a.point(p, color="accent", r=2.2)
    a.label((2, -1), "(2, -1)", pos="above right", size="scriptsize")
    a.caption = r"$3x + 5y = 1$"
    grid(b, -2, 3, -2, 2)
    line(b, 4, 6, 2, -2, 3, color="muted", width=0.6, dash="dashed")
    line(b, 4, 6, 1, -2, 3, color="accent", width=1.1)
    for p in P2:
        if -2 <= p[0] <= 3 and -2 <= p[1] <= 2:
            b.point(p, color="ink", hollow=True, r=2.2)
    b.caption = r"$4x + 6y = 1$ misses them all"
