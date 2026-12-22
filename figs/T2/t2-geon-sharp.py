"""T2, Chapter 5, fig:geon-sharp. The open square of side 2, and the open unit squares around the points of Z^2.

The program checks the area 4, that 0 is the only point of Z^2 in the open square, that the 8 nearest points are on its
boundary, and that the open unit squares around two different points are disjoint.
"""

from mhb.figlib import WIDE, figure

R = range(-2, 3)
Z2 = [(x, y) for x in R for y in R]
assert [p for p in Z2 if max(map(abs, p)) < 1] == [(0, 0)] and 2 * 2 == 4
EDGE = [p for p in Z2 if max(map(abs, p)) == 1]
assert len(EDGE) == 8
assert all(max(abs(p[0] - q[0]), abs(p[1] - q[1])) >= 1 for p in Z2 for q in Z2 if p != q)

ALT = ("Two panels with the points of a square grid. Left, a shaded square with a dashed boundary around 0. Eight grid "
       "points lie on the boundary and only 0 lies inside. Right, a shaded unit square with a dashed boundary around each "
       "of the grid points, and the squares touch along their sides.")


def square(p, h):
    return [(p[0] - h, p[1] - h), (p[0] + h, p[1] - h), (p[0] + h, p[1] + h), (p[0] - h, p[1] + h)]


@figure("t2-geon-sharp", size=(WIDE, 2.1), panels=2, alt=ALT)
def plot(a, b):
    a.path(square((0, 0), 1), closed=True, color="accent", fill="accent!18", width=0.9, dash="dashed", layer=1)
    for p in Z2:
        a.point(p, color="ink", r=1.8, hollow=p in EDGE)
    a.label((0, 0), "0", pos="below right", size="footnotesize")
    for p in Z2:
        b.path(square(p, 0.5), closed=True, color="accent", fill="accent!18" if sum(p) % 2 == 0 else "accent!8",
               width=0.5, dash="dashed", layer=1)
        b.point(p, color="ink", r=1.8)
