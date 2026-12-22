"""A1, Chapter 7, fig:determinants-opening. The determinant is the signed area of the image of the unit square.

(a) A with the columns (3, 1) and (1, 2): the image of the unit square has area det A = 5, and the turn from A e1 to
A e2 is counterclockwise, as from e1 to e2. (b) B with the columns (1, 2) and (2, 1): det B = -3, and the turn from
B e1 to B e2 is clockwise. The method: the program computes both determinants and the sign of each turn, and draws the
image of the grid as the lattice of the two columns.
"""

from c3kit import plane
from c7kit import det2, turn

from mhb.figlib import FULL, figure, style

A = [[3, 1], [1, 2]]
B = [[1, 2], [2, 1]]
COLS = {"A": ((3, 1), (1, 2)), "B": ((1, 2), (2, 1))}
assert det2(*COLS["A"]) == 5 and det2(*COLS["B"]) == -3
assert all(COLS[k] == ((M[0][0], M[1][0]), (M[0][1], M[1][1])) for k, M in (("A", A), ("B", B)))
WINDOW = (-1.2, 4.6, -1.0, 3.6)


ALT = ("Two slanted grids. (a) A shaded parallelogram on arrows A e1, the flatter, and A e2, marked 5; a curved "
       "arrow turns counterclockwise from A e1 to A e2. (b) A parallelogram on B e1, the steeper, and B e2, marked "
       "minus 3; a curved arrow turns clockwise from B e1 to B e2.")


@figure("a1-determinants-opening", size=(FULL, 2.3), panels=2, alt=ALT)
def opening(a, b):
    for c, M, name in ((a, A, "A"), (b, B, "B")):
        plane(c, M, r=4, window=WINDOW)
        u, v = COLS[name]
        c.region([(0, 0), u, (u[0] + v[0], u[1] + v[1]), v], color="accent", k=0.8, edge="ink", width=style.CTRL)
        out = {"A": ("below right", "above left"), "B": ("above left", "below right")}[name]
        c.arrow((0, 0), u, label=rf"{name}\mathbf{{e}}_1", pos=out[0])
        c.arrow((0, 0), v, label=rf"{name}\mathbf{{e}}_2", pos=out[1])
        turn(c, u, v, r=0.9)
        c.label(((u[0] + v[0]) / 2, (u[1] + v[1]) / 2), str(det2(u, v)), pos="center")
    a.caption = r"$\det A = 5$, counterclockwise"
    b.caption = r"$\det B = -3$, clockwise"
