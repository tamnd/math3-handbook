"""C21, Chapter 2, fig:zsum-separation. The set K of the proof of the minimax theorem, for two rows.

The columns of B are b_1 = (-0.4, 3), b_2 = (0.4, 1.6), b_3 = (1.6, 0.4) and b_4 = (3, -0.3). The set K is their
convex hull plus the quadrant w >= 0, so its lower left boundary is the ray up from b_1, the edges b_1 b_2, b_2 b_3
and b_3 b_4, and the ray to the right from b_4. The program checks that this boundary turns always the same way, so
that it bounds a convex set, and that the point of the boundary nearest to 0 is p = (1, 1) on the edge b_2 b_3.
So 0 is not in K, the line x_1 + x_2 = 1 separates 0 from K, and p has no negative entry.
"""

from fractions import Fraction as F

from mhb.figlib import figure

B = [(F(-2, 5), F(3)), (F(2, 5), F(8, 5)), (F(8, 5), F(2, 5)), (F(3), F(-3, 10))]
# the slopes of the edges increase from the vertical ray to the horizontal ray: the boundary is convex
slopes = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(B, B[1:])]
assert slopes == sorted(slopes) and all(s < 0 for s in slopes)


def nearest_on_segment(a, b):
    """The point of the segment from a to b nearest to 0."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = -(a[0] * dx + a[1] * dy) / (dx * dx + dy * dy)
    t = min(max(t, F(0)), F(1))
    return (a[0] + t * dx, a[1] + t * dy)


cands = [nearest_on_segment(a, b) for a, b in zip(B, B[1:])]
cands.append((B[0][0], max(B[0][1], F(0))))  # the ray up from b_1
cands.append((max(B[-1][0], F(0)), B[-1][1]))  # the ray to the right from b_4
P = min(cands, key=lambda q: q[0] ** 2 + q[1] ** 2)
assert P == (1, 1) and P[0] ** 2 + P[1] ** 2 > 0

X0, X1, Y0, Y1 = -0.9, 3.4, -0.9, 3.4
ALT = ("A plane with the origin 0 marked. Four dots b_1 to b_4 lie on a curve that falls from the upper left to the "
       "lower right. The shaded set K lies above and to the right of the broken line through the four dots. An "
       "accent arrow goes from 0 to the point p = (1, 1) on the edge from b_2 to b_3, the point of K nearest to 0, "
       "and a dashed line x_1 + x_2 = 1, at right angles to the arrow, passes between 0 and K.")


@figure("c21-zsum-separation", size=(2.9, 2.9), alt=ALT)
def separation(p):
    p.view(X0, X1, Y0, Y1)
    pts = [(float(a), float(b)) for a, b in B]
    p.region([(pts[0][0], Y1)] + pts + [(X1, pts[-1][1]), (X1, Y1)], color="accent")
    p.segment((X0, 0), (X1, 0), color="muted", width=0.5)
    p.segment((0, Y0), (0, Y1), color="muted", width=0.5)
    p.segment((pts[0][0], Y1), pts[0], color="ink", width=1.0)
    for a, b in zip(pts, pts[1:]):
        p.segment(a, b, color="ink", width=1.0)
    p.segment(pts[-1], (X1, pts[-1][1]), color="ink", width=1.0)
    p.segment((X0, 1 - X0), (1 - Y0, Y0), color="ink", width=0.8, dash="dashed")
    p.arrow((0, 0), (1, 1), color="accent", width=1.1)
    for k, (q, pos) in enumerate(zip(pts, ("left", "left", "below", "below"))):
        p.point(q, r=1.8)
        p.label(q, "b_%d" % (k + 1), pos=pos, gap=4)
    p.point((0, 0), r=1.6)
    p.label((0, 0), "0", pos="below left", gap=3)
    p.point((1, 1), r=1.8, )
    p.label((1, 1), "p", pos="above right", gap=3, color="accent")
    p.label((2.4, 2.4), "K", gap=0)
