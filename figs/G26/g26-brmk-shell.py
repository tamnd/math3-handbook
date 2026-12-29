"""G26, Chapter 5, fig:brmk-shell. The shell (K + sB) minus K for a pentagon and for a disc of the same area.

K is a convex pentagon scaled to area 1, and s = 0.12. The body K + sB is drawn as the convex hull of circles of
radius s around the vertices. The program checks that its area is p s + pi s^2, with p the perimeter, and that the
disc of area 1 has the smaller perimeter 2 sqrt(pi) and the smaller shell.
"""

import math

from mhb.figlib import FULL, figure

RAW = [(0.0, 0.0), (1.4, -0.1), (1.7, 0.9), (0.8, 1.5), (-0.2, 0.9)]
S = 0.12


def area(pts):
    return 0.5 * sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))


def perimeter(pts):
    return sum(math.dist(p, q) for p, q in zip(pts, pts[1:] + pts[:1]))


def hull(pts):
    pts = sorted(set(pts))

    def half(seq):
        out = []
        for p in seq:
            while len(out) >= 2 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                                     - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(p)
        return out

    lo, hi = half(pts), half(pts[::-1])
    return lo[:-1] + hi[:-1]


f = 1 / math.sqrt(area(RAW))
cx = sum(x for x, _ in RAW) / len(RAW)
cy = sum(y for _, y in RAW) / len(RAW)
K = [(f * (x - cx), f * (y - cy)) for x, y in RAW]
assert math.isclose(area(K), 1.0) and len(hull(K)) == 5
N = 2000
OUTER = hull([(x + S * math.cos(2 * math.pi * j / N), y + S * math.sin(2 * math.pi * j / N))
              for x, y in K for j in range(N)])
P = perimeter(K)
assert abs(area(OUTER) - (1 + P * S + math.pi * S * S)) < 1e-4
R = 1 / math.sqrt(math.pi)
assert P > 2 * math.sqrt(math.pi) and math.isclose(2 * math.pi * R, 2 * math.sqrt(math.pi))
assert P * S + math.pi * S * S > 2 * math.pi * R * S + math.pi * S * S


def disc(r, n=240):
    return [(r * math.cos(2 * math.pi * j / n), r * math.sin(2 * math.pi * j / n)) for j in range(n)]


ALT = ("Two panels. Left: a convex pentagon of area one, surrounded by a thin shell of constant width whose outer "
       "boundary has straight parts along the sides and circular arcs at the corners. Right: a disc of area one "
       "with a ring of the same width around it.")


@figure("g26-brmk-shell", size=(FULL, 2.3), panels=2, cols=2, alt=ALT)
def shellfig(a, b):
    for cv in (a, b):
        cv.view(-1.0, 1.0, -0.9, 0.9)
    a.region(OUTER, color="accent", edge="accent")
    a.region(K, color="light", k=1.0, edge="ink")
    a.label((0.0, 0.0), "K", pos="center")
    a.label(OUTER[0], "K + sB", pos="below left", size="footnotesize")
    b.region(disc(R + S), color="accent", edge="accent")
    b.region(disc(R), color="light", k=1.0, edge="ink")
    b.label((0.0, 0.0), "D", pos="center")
