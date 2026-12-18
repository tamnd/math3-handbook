"""C4, Chapter 1, fig:cvxs-hull-caratheodory. Twelve points in the plane, their convex hull, and a point of the hull
written as a convex combination of three of the points, as Carathéodory's theorem promises in the plane.

The hull is computed by Andrew's monotone chain, the Python copy of Hull2D in examples/C4/convex. The program checks
that the hull has the six vertices (-1, 2), (0, 0), (3, 1/2), (4, 2), (3, 4), (1, 7/2), and that
p = (2, 2) = 1/4 (0, 0) + 5/12 (4, 2) + 1/3 (1, 3.5) with positive weights of sum 1, in exact arithmetic."""

from fractions import Fraction as Fr

from _c4 import hull2d
from mhb.figlib import WIDE, figure

H = Fr(1, 2)
PTS = [(0, 0), (3, H), (4, 2), (3, 4), (1, 3 + H), (-1, 2), (1, 1), (2, 1), (2 + H, 1), (H, 2 + H), (3, 2 + H),
       (1 + H, 3)]
assert len(PTS) == 12 and len(set(PTS)) == 12
HULL = hull2d(PTS)
assert HULL == [(-1, 2), (0, 0), (3, H), (4, 2), (3, 4), (1, 3 + H)], HULL
P = (Fr(2), Fr(2))
TRI = [(0, 0), (4, 2), (1, 3 + H)]
W = [Fr(1, 4), Fr(5, 12), Fr(1, 3)]
assert all(w > 0 for w in W) and sum(W) == 1
assert tuple(sum(w * q[i] for w, q in zip(W, TRI)) for i in range(2)) == P
assert P not in PTS

ALT = ("Twelve black dots in the plane. The convex hull, a hexagon with six of the dots as corners, is tinted. "
       "An accent triangle joins three corners, (0, 0), (4, 2) and (1, 3.5), and an accent point p = (2, 2) inside "
       "it is labelled with its weights 1/4, 5/12 and 1/3.")


@figure("c4-cvxs-hull-caratheodory", size=(WIDE, 2.3), alt=ALT)
def hull(c):
    c.region([tuple(map(float, q)) for q in HULL], color="muted", edge="ink")
    c.polygon([tuple(map(float, q)) for q in TRI], color="accent", width=1.0)
    for q in PTS:
        c.point(tuple(map(float, q)))
    c.point((2.0, 2.0), label=r"p", pos="below right", color="accent")
    c.label((0, 0), r"\tfrac14", pos="below", color="accent", size="footnotesize")
    c.label((4, 2), r"\tfrac{5}{12}", pos="right", color="accent", size="footnotesize")
    c.label((1, 3.5), r"\tfrac13", pos="above left", color="accent", size="footnotesize")
