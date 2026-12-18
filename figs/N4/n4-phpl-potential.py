"""N4, Chapter 11, fig:phpl-potential. A potential with two wells and the portrait of x'' = -V'(x).

V(x) = x^4/4 - x^3/3 - x^2 has V' = x(x - 2)(x + 1): minima at -1 (V = -5/12) and 2 (V = -8/3), a maximum at 0
(V = 0). The level E = 0 meets the axis at the roots 0 and (4 +- sqrt 160)/6 = -1.4415, 2.7749 of 3x^2 - 4x - 12.
Each closed level E = e is drawn as y = +-sqrt(2(e - V(x))) between two consecutive roots of V(x) = e, with points
packed near the ends by x = m - h cos t. Panel (a) draws V and, for each level, the segment of the line V = e where
V <= e, under which the orbit lies. The program checks the roots and that E stays constant along an rk4 solution.
"""

import math

import numpy as np
from n4kit import frame
from phplkit import solve

from mhb.figlib import WIDE, figure, style


def V(x):
    return x ** 4 / 4 - x ** 3 / 3 - x ** 2


def well(p):
    return np.array([p[1], -(p[0] ** 3 - p[0] ** 2 - 2 * p[0])])


R8 = sorted(r.real for r in np.roots([3, -4, -12]))
assert abs(R8[0] + 1.4415) < 1e-4 and abs(R8[1] - 2.7749) < 1e-4
assert abs(V(-1) + 5 / 12) < 1e-12 and abs(V(2) + 8 / 3) < 1e-12
LEVELS = [(-0.25, "ink"), (-2.0, "ink"), (-1.0, "ink"), (0.0, "accent"), (0.8, "ink")]


def roots(e):
    r = np.roots([0.25, -1 / 3, -1, 0, -e])
    return sorted(x.real for x in r if abs(x.imag) < 1e-9)


def loops(e):
    """The closed curves of the level e, as lists of points, and the x-intervals under them."""
    rs = roots(e)
    out = []
    for a, b in zip(rs[:-1], rs[1:]):
        if V((a + b) / 2) < e:
            t = np.linspace(0, math.pi, 200)
            xs = (a + b) / 2 - (b - a) / 2 * np.cos(t)
            ys = np.sqrt(np.maximum(0.0, 2 * (e - V(xs))))
            pts = list(zip(xs, ys)) + list(zip(xs[::-1], -ys[::-1]))
            out.append(([(float(x), float(y)) for x, y in pts], (a, b)))
    return out


for e, _ in LEVELS:
    for pts, _ in loops(e):
        p0 = np.array(pts[60])
        path = solve(well, p0, 4.0, 4000)
        en = [0.5 * q[1] ** 2 + V(q[0]) for q in path]
        assert max(en) - min(en) < 1e-6
assert len(loops(-0.25)) == 2 and len(loops(0.0)) == 2 and len(loops(-1.0)) == 1 and len(loops(0.8)) == 1

ALT = ("Two panels. Left: the graph of a quartic with a shallow well at x = -1 and a deep well at x = 2, with "
       "horizontal segments at several heights inside the wells. Right: closed curves around the points -1 and 2, "
       "an accent figure eight through the origin that encloses both, and one large curve around everything.")


@figure("n4-phpl-potential", size=(WIDE, 2.4), panels=2, share=False, alt=ALT)
def potential(a, b):
    a.view(-1.9, 3.2, -3.1, 1.5)
    a.axes(-1.8, 3.1, -3.0, 1.4, xlabel="x", ylabel="V", xticks=[], yticks=[-2, 1], zero="")
    a.function(V, -1.75, 3.05, n=300, color="ink", width=style.CURVE)
    for e, col in LEVELS:
        for _, (lo, hi) in loops(e):
            a.segment((lo, e), (hi, e), color=col, width=style.CTRL, dash="dashed" if col == "ink" else "solid")
    a.caption = "the potential"
    frame(b, -1.9, 3.2, -2.9, 2.9)
    b.caption = "the portrait"
    for e, col in LEVELS:
        for pts, _ in loops(e):
            b.path(pts, color=col, width=style.CURVE if col == "accent" else style.CTRL, closed=True)
            top = max(pts, key=lambda q: q[1])
            b.arrow((top[0] - 0.08, top[1]), (top[0] + 0.12, top[1]), color=col, width=style.CTRL)
    for x in (-1, 2):
        b.point((x, 0), color="ink", r=2.0)
        b.label((x + 0.05, -0.25) if x < 0 else (x, 0), str(x), pos="center" if x < 0 else "below", size="scriptsize",
                halo=True, gap=3)
        a.point((x, V(x)), color="ink", r=1.7)
        a.label((x, V(x)), str(x), pos="below", size="footnotesize", gap=3)
    b.point((0, 0), hollow=True, r=2.0)
