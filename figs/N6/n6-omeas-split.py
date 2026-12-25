"""N6, Chapter 3, fig:omeas-split. The test of Carathéodory: a test set E cut by a set A.

Left: in the plane, the test set E is the ellipse with half axes 1.6 and 0.9 centred at the origin, and A is the
disc of radius 1 centred at (1.2, 0.3). The piece E ∩ A is dark and the piece E minus A is light. The set A passes
the test if the outer measure of E is the sum of the outer measures of the two pieces, for every test set E. For
the ellipse and the disc both pieces have an area, and the program checks that the two areas add up to the area of
E, 1.44 pi = 4.5239: it clips the polygon of the ellipse by the disc and computes the areas with the shoelace
formula.

Right: on the line, the test set is E = [0.3, 1.6] and A is the half line [1, oo). The pieces are [1, 1.6] and
[0.3, 1), of lengths 0.6 and 0.7, which add up to 1.3.
"""

import math

from mhb.figlib import FULL, figure

N = 720
ELL = [(1.6 * math.cos(2 * math.pi * k / N), 0.9 * math.sin(2 * math.pi * k / N)) for k in range(N)]
C, R = (1.2, 0.3), 1.0
DISC = [(C[0] + R * math.cos(2 * math.pi * k / N), C[1] + R * math.sin(2 * math.pi * k / N)) for k in range(N)]


def area(poly):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]))) / 2


def clip(subject, clipper):
    """Sutherland-Hodgman: the part of the polygon `subject` inside the convex counterclockwise polygon `clipper`."""
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        inp, out = out, []
        side = lambda p: (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax)
        for p, q in zip(inp, inp[1:] + inp[:1]):
            sp, sq = side(p), side(q)
            if sp >= 0:
                out.append(p)
            if (sp >= 0) != (sq >= 0):
                t = sp / (sp - sq)
                out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


CAP = clip(ELL, DISC)
A_E, A_CAP = area(ELL), area(CAP)
A_REST = A_E - A_CAP
assert abs(A_E - 1.44 * math.pi) < 1e-3, A_E
assert 0.5 < A_CAP < A_E - 0.5
# the area of E minus A computed directly, from a fine grid, agrees with A_E - A_CAP
g, cnt = 0.004, 0
for i in range(int(3.2 / g)):
    for j in range(int(1.8 / g)):
        x, y = -1.6 + (i + 0.5) * g, -0.9 + (j + 0.5) * g
        if (x / 1.6) ** 2 + (y / 0.9) ** 2 <= 1 and (x - C[0]) ** 2 + (y - C[1]) ** 2 > R * R:
            cnt += 1
assert abs(cnt * g * g - A_REST) < 0.01, (cnt * g * g, A_REST)

ALT = ("Two panels. Left: an ellipse E and a circle A that overlaps its right end; the part of E inside A is dark "
       "and the rest of E is light. Right: a number line with the interval E from 0.3 to 1.6 and the half line A "
       "from 1 to the right; the piece of E in A, of length 0.6, is dark and the piece outside, of length 0.7, is "
       "light.")


@figure("n6-omeas-split", size=(FULL, 1.8), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def split(a, b):
    a.region(ELL, color="accent", k=0.85, edge="ink", width=0.6)
    a.region(CAP, color="accent", k=0.45)
    a.path(DISC, color="ink", width=0.6, dash="dashed", closed=True)
    a.label((-0.7, 0.0), r"E \setminus A", pos="center")
    a.label((1.05, 0.05), r"E \cap A", pos="center")
    a.label((2.2, 0.95), "A", pos="center")
    a.label((-1.45, 0.75), "E", pos="center")
    a.view(-1.8, 2.4, -1.0, 1.35)
    b.number_line(0, 2, step=0.5, y=0, over=0.1)
    b.segment((1.0, 0.45), (2.3, 0.45), color="ink", width=0.8, arrow="->")
    b.point((1.0, 0.45), color="ink", r=1.4)
    b.label((1.6, 0.45), "A", pos="above", gap=3)
    b.region([(0.3, 0.12), (1.0, 0.12), (1.0, 0.28), (0.3, 0.28)], color="accent", k=0.85)
    b.region([(1.0, 0.12), (1.6, 0.12), (1.6, 0.28), (1.0, 0.28)], color="accent", k=0.45)
    b.path([(0.3, 0.12), (1.6, 0.12), (1.6, 0.28), (0.3, 0.28)], color="ink", width=0.6, closed=True)
    b.label((0.65, 0.28), "0.7", pos="above", size="footnotesize", gap=2)
    b.label((1.3, 0.28), "0.6", pos="above", size="footnotesize", gap=2)
    b.label((0.3, 0.2), "E", pos="left", gap=4)
    b.view(-0.2, 2.5, -0.35, 0.9)
