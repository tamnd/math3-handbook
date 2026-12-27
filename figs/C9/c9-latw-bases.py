"""C9, Chapter 10, fig:latw-bases. Two bases of the running lattice y = 3x (mod 11) and their cells.

The good basis (1, 3), (3, -2) and the bad basis (23, 14), (37, 23). The program asserts that the four vectors lie
in the lattice and that both determinants are -11 and 11, so that each pair is a basis (an index argument: a pair of
lattice vectors with |det| = det L spans L). It asserts that the long cell has 0.54 degrees between its sides.
"""

from math import acos, degrees, hypot

from mhb.figlib import figure, style, tint

GOOD = ((1, 3), (3, -2))
BAD = ((23, 14), (37, 23))


def inside(v):
    return (v[1] - 3 * v[0]) % 11 == 0


def det(b):
    return b[0][0] * b[1][1] - b[0][1] * b[1][0]


assert all(inside(v) for v in GOOD + BAD)
assert det(GOOD) == -11 and det(BAD) == 11
ANGLE = degrees(acos((23 * 37 + 14 * 23) / (hypot(23, 14) * hypot(37, 23))))
assert abs(ANGLE - 0.54) < 0.005

X0, X1, Y0, Y1 = -3, 62, -4, 39
PTS = [(x, y) for x in range(X0, X1 + 1) for y in range(Y0, Y1 + 1) if inside((x, y))]


def cell(b):
    (a1, a2), (c1, c2) = b
    return [(0, 0), (a1, a2), (a1 + c1, a2 + c2), (c1, c2)]


ALT = ("A field of dots, the points of the lattice. Near the origin a small accent parallelogram, the cell of the "
       "short vectors (1, 3) and (3, -2). From the origin a long thin parallelogram runs up to the point (60, 37), "
       "the cell of the long vectors (23, 14) and (37, 23). Its sides are almost parallel, and many dots lie near "
       "it. Both cells have area 11.")


@figure("c9-latw-bases", size=(4.6, 3.05), alt=ALT)
def bases(c):
    c.view(X0, X1, Y0, Y1)
    c.scatter(PTS, color="ink", r=1.1)
    c.polygon(cell(BAD), fill=tint("muted", 0.85), color="ink", width=style.CTRL)
    c.region(cell(GOOD), color="accent", k=0.55, edge="accent", width=style.CTRL)
    for v in BAD:
        c.arrow((0, 0), v, color="ink", width=style.VECTOR)
    for v in GOOD:
        c.arrow((0, 0), v, color="accent", width=style.CURVE)
    c.label((23, 14), "(23, 14)", pos="below right", size="footnotesize", halo=True)
    c.label((37, 23), "(37, 23)", pos="above left", size="footnotesize", halo=True)
    c.label((1, 3), "(1, 3)", pos="above left", color="accent", size="footnotesize", halo=True)
    c.label((3, -2), "(3, -2)", pos="below right", color="accent", size="footnotesize", halo=True)
