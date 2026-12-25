"""N23, Chapter 1, fig:gmfn-p-balls. The curves |x|^p + |y|^p = 1 for p = 1/2, 1, 2 and 4.

By the integral of Dirichlet the area inside is 4 Gamma(1 + 1/p)^2 / Gamma(1 + 2/p). The program checks this value against
the area of the drawn polygon, against the values 2/3, 2, pi and 3.7081 of the caption, and that a point of the curve
with the smaller p is inside the curve with the larger p.
"""

import math

from mhb.figlib import FULL, figure

PS = [(0.5, "series3"), (1, "ink"), (2, "series1"), (4, "series2")]


def quarter(p, n=400):
    """Points of the curve in the first quadrant from (1, 0) to (0, 1)."""
    out = []
    for i in range(n + 1):
        t = math.pi / 2 * i / n
        out.append((max(math.cos(t), 0.0) ** (2 / p), math.sin(t) ** (2 / p)))
    return out


def ring(p):
    q = quarter(p)
    pts = q + [(-x, y) for x, y in q[::-1][1:]]
    return pts + [(x, -y) for x, y in pts[::-1][1:-1]]


def area(pts):
    return sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(pts, pts[1:] + pts[:1])) / 2


for (_p, _c), _v in zip(PS, (2 / 3, 2, math.pi, 3.7081)):
    _a = 4 * math.gamma(1 + 1 / _p) ** 2 / math.gamma(1 + 2 / _p)
    assert abs(_a - _v) < 5e-5 and abs(area(ring(_p)) - _a) < 2e-3
for (_p, _c), (_q, _d) in zip(PS, PS[1:]):
    assert all(x ** _q + y ** _q <= 1 + 1e-9 for x, y in quarter(_p))

ALT = ("Four closed curves around the origin, one inside the other. They meet at the four points at the distance 1 on the "
       "axes. The curve for p = 1/2 bends inward like a star, the curve for p = 1 is a square on its corner, the curve "
       "for p = 2 is a circle, and the curve for p = 4 is nearly the dashed square around all of them.")


@figure("n23-gmfn-p-balls", size=(FULL * 0.55, 2.7), alt=ALT)
def balls(c):
    c.axes(-1.2, 1.2, -1.2, 1.2, xticks=[-1, 1], yticks=[-1, 1], over=0.1, zero="", bare=("x-1", "x1", "y-1", "y1"))
    c.path([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="muted", width=0.6, dash="dashed", closed=True)
    for p, col in PS:
        c.path(ring(p), color=col, width=1.1, closed=True)
        t = 2 ** (-1 / p)
        c.label((t, t), {0.5: r"\frac12"}.get(p, str(p)), pos=225, size="scriptsize", color=col, gap=2)
    c.label((1, 0), "1", pos="below right", size="footnotesize", gap=3)
    c.label((0, 1), "1", pos="above right", size="footnotesize", gap=3)
