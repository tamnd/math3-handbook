"""G14, Chapter 2, fig:cech-doubled. Two lines and two planes that are glued outside the origin, with the overlaps."""

from mhb.figlib import FULL, figure

ALT = ("Two columns. Left: two parallel lines U_1 and U_2 with a marked origin on each, and thin vertical lines that "
       "join the other points. Below them the overlap, one line with a hole at the origin. Right: the same with two "
       "parallel planes, and below them a plane with a hole at the origin.")
LEVEL = (3.0, 1.75, 0.0)
W, H = 1.75, 0.42
SHEAR = 0.55


def plane(x, y, u, v):
    return (x + W * u + SHEAR * v, y + H * v)


SPOTS = ((-0.7, -0.6), (-0.6, 0.6), (0.65, -0.6), (0.75, 0.6))
assert all(s != (0, 0) for s in SPOTS)


@figure("g14-cech-doubled", size=(FULL, 2.3), alt=ALT)
def doubled(c):
    x = 0.0
    for y, name in zip(LEVEL[:2], ("U_1", "U_2")):
        c.segment((x - 2, y), (x + 2, y), color="ink", width=1.2)
        c.label((x - 2.1, y), name, pos="left")
    for t in (-1.6, -1.0, -0.4, 0.4, 1.0, 1.6):
        c.segment((x + t, LEVEL[1]), (x + t, LEVEL[0]), color="muted", width=0.5, dash="dashed")
    for y in LEVEL[:2]:
        c.point((x, y), color="accent", r=2.6)
    c.segment((x - 2, 0), (x + 2, 0), color="ink", width=1.2)
    c.point((x, 0), hollow=True, r=2.6, color="accent")
    c.label((x - 2.1, 0), r"U_1 \cap U_2", pos="left")
    c.label((x, -0.62), r"t \neq 0", pos="below")
    x = 6.4
    box = ((-1, -1), (1, -1), (1, 1), (-1, 1))
    for k, y in enumerate(LEVEL):
        c.region([plane(x, y, *p) for p in box], color="muted", k=0.88, edge="ink", width=0.8)
    for s in SPOTS:
        (a, b), (_, d) = plane(x, LEVEL[1], *s), plane(x, LEVEL[0], *s)
        c.segment((a, b), (a, d), color="muted", width=0.5, dash="dashed")
    for y in LEVEL[:2]:
        c.point((x, y), color="accent", r=2.6)
    c.point((x, 0), hollow=True, r=2.6, color="accent")
    for y, name in zip(LEVEL, ("U_1", "U_2", r"U_1 \cap U_2")):
        c.label((x + W + SHEAR + 0.1, y), name, pos="right")
    c.label((x, -0.62), r"(x, y) \neq (0, 0)", pos="below")
