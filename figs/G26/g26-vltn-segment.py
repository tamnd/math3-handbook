"""G26, Chapter 12, fig:vltn-segment. A polygon plus a segment, as in Step 3 of the proof of thm:vltn-klain.

Panel (a): the pentagon P with the corners (0, 0), (2, 0), (2.4, 1), (1.2, 1.8), (0.2, 1.1) and v = (0, 1). The upper
edges are the three edges whose outer normal has a positive second coordinate, and P + [0, v] is P with the prisms
over them. Panel (b): the prism over the edge F from (2.4, 1) to (1.2, 1.8), where m = 1; the line at the height
m + |v| = 2 cuts off a triangle, which moves down by v and fills the gap under F. The program checks the formula
area(P + [0, v]) = area(P) + |v| length(pi(P)) and the areas of the parts of the prism.
"""

import math

from mhb.figlib import FULL, figure

P = [(0.0, 0.0), (2.0, 0.0), (2.4, 1.0), (1.2, 1.8), (0.2, 1.1)]
V = (0.0, 1.0)


def area(pts):
    s = 0.0
    for i in range(len(pts)):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % len(pts)]
        s += x0 * y1 - x1 * y0
    return abs(s) / 2


def hull(pts):
    pts = sorted(set(pts))

    def half(seq):
        h = []
        for p in seq:
            while len(h) >= 2 and ((h[-1][0] - h[-2][0]) * (p[1] - h[-2][1])
                                   - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0])) <= 0:
                h.pop()
            h.append(p)
        return h

    lo, up = half(pts), half(reversed(pts))
    return lo[:-1] + up[:-1]


def upper_edges(poly):
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        normal = (q[1] - p[1], p[0] - q[0])  # outer normal of a counterclockwise polygon
        if normal[0] * V[0] + normal[1] * V[1] > 1e-12:
            out.append((p, q))
    return out


UP = upper_edges(P)
assert len(UP) == 3
SUM = hull(P + [(x + V[0], y + V[1]) for x, y in P])
width = max(x for x, _ in P) - min(x for x, _ in P)
assert math.isclose(area(SUM), area(P) + math.hypot(*V) * width)
assert math.isclose(area(SUM), area(P) + sum(area([p, q, (q[0], q[1] + 1), (p[0], p[1] + 1)]) for p, q in UP))

F0, F1 = (2.4, 1.0), (1.2, 1.8)
M, TOP = 1.0, 2.0
PRISM = [F0, F1, (1.2, 2.8), (2.4, 2.0)]
LOWER = [F0, F1, (1.2, 2.0), (2.4, 2.0)]
UPPER = [(1.2, 2.0), (1.2, 2.8), (2.4, 2.0)]
MOVED = [(x, y - 1.0) for x, y in UPPER]
assert math.isclose(area(LOWER) + area(UPPER), area(PRISM))
assert math.isclose(area(LOWER) + area(MOVED), (2.4 - 1.2) * 1.0)

ALT = ("Two panels. Left: a pentagon P and, above its three upper edges, three parallelograms of height one that "
       "together with P form P plus a vertical segment. Right: one of these parallelograms, cut by a horizontal line; "
       "the triangle above the line, drawn dashed, moves down by v into the gap under the edge F, and the two parts "
       "form a rectangle over the shadow of F.")


@figure("g26-vltn-segment", size=(FULL, 2.2), panels=2, share=True, ratios=(1.15, 1.0), alt=ALT)
def segfig(a, b):
    a.view(-0.4, 2.9, -0.3, 3.0)
    a.region(P, color="light", k=1.0, edge="ink")
    for p, q in UP:
        a.region([p, q, (q[0], q[1] + 1), (p[0], p[1] + 1)], color="accent", k=0.75, edge="accent", width=0.6)
    a.label((1.1, 0.6), "P", pos="center")
    a.arrow((2.6, 0.1), (2.6, 1.1), label="v", pos="right")

    b.view(0.6, 3.6, 0.6, 3.0)
    b.region(LOWER, color="light", k=1.0, edge="ink")
    b.region(MOVED, color="accent", k=0.75, edge="accent")
    b.polygon(UPPER, color="accent", dash="dashed")
    b.segment(F0, F1, color="ink", width=1.2)
    b.label((1.8, 1.4), "F", pos="below left", size="footnotesize", gap=5.0)
    b.segment((2.5, TOP), (2.75, TOP), color="muted", width=0.4)
    b.label((2.75, TOP), "m + |v|", pos="right", size="footnotesize")
    b.segment((2.5, M), (2.75, M), color="muted", width=0.4)
    b.label((2.75, M), "m", pos="right", size="footnotesize")
    b.arrow((1.35, 2.5), (1.35, 1.5), color="accent", width=0.6)
