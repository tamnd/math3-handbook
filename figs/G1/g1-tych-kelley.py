"""G1, Chapter 9, fig:tych-kelley. The spaces of Kelley's proof that Tychonoff's theorem implies choice.

Four rows, one for each index i = 1, ..., 4. Row i holds the set X_i, drawn as a rounded box of dots (5, 3, 6 and 4
points), and the extra point infinity to the right, outside the box. A point of the product Y is a path that takes
one point in each row. The dashed path takes points of X_1 and X_2 and the point infinity in rows 3 and 4, so it
lies in F_1 and F_2 and in no other F_i. The solid path takes a point of X_i in each row, so it lies in all the F_i
and is a choice function. The program checks these memberships from the coordinates of the paths.
"""

from mhb.figlib import FULL, figure

SIZES = (5, 3, 6, 4)
INF = 7.0
ROWS = (3.0, 2.0, 1.0, 0.0)
SOLID = (2, 1, 4, 0)
DASHED = (4, 0, None, None)


def xpos(k):
    return 0.6 + 0.9 * k


def in_F(path, i):
    return path[i] is not None and 0 <= path[i] < SIZES[i]


assert [in_F(SOLID, i) for i in range(4)] == [True] * 4
assert [in_F(DASHED, i) for i in range(4)] == [True, True, False, False]
ALT = ("Four rows. Each row has a rounded box with a few dots, labelled X 1 to X 4 at the left, and one more dot "
       "outside the box at the right, labelled infinity. A solid line goes down through one dot inside each box. A "
       "dashed line goes through dots in the first two boxes and then through the infinity dots of rows three and "
       "four.")


def pts(path):
    return [(INF if k is None else xpos(k), ROWS[i]) for i, k in enumerate(path)]


@figure("g1-tych-kelley", size=(FULL * 0.85, 2.3), alt=ALT)
def kelley(c):
    c.view(-0.9, 7.8, -0.45, 3.45)
    for i, (n, y) in enumerate(zip(SIZES, ROWS)):
        c.rounded_rect(0.2, y - 0.28, xpos(n - 1) + 0.4, y + 0.28, r=0.12, color="ink", width=0.6)
        for k in range(n):
            c.point((xpos(k), y), r=1.1, color="muted")
        c.point((INF, y), r=1.3)
        c.label((0.2, y), f"X_{i + 1}", pos="left", size="scriptsize", gap=3)
        c.label((INF, y), r"\infty", pos="right", size="scriptsize", gap=3)
    c.path(pts(DASHED), color="muted", width=0.9, dash="dashed")
    c.path(pts(SOLID), color="accent", width=1.1)
    for p in pts(SOLID):
        c.point(p, r=1.4, color="accent")
    for p in pts(DASHED):
        c.point(p, r=1.3, color="ink", hollow=True)
