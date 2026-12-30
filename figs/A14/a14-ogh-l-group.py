"""A14, Chapter 5, fig:ogh-l-group. In Z^2 with the order by coordinates, the points x = (1, 3), y = (4, 1), their
join (4, 3) and their meet (1, 1), the corners of a dashed rectangle. Checked by the asserts: the join and the meet
are the maximum and the minimum in each coordinate, and x - (x v y) + y is the meet."""

from mhb.figlib import figure

X, Y = (1, 3), (4, 1)
J = tuple(max(u, v) for u, v in zip(X, Y))
M = tuple(min(u, v) for u, v in zip(X, Y))
assert J == (4, 3) and M == (1, 1)
assert tuple(x - j + y for x, j, y in zip(X, J, Y)) == M

ALT = ("A grid from 0 to 5 in both directions with a dashed rectangle. Its corners are x at (1, 3), y at (4, 1), "
       "x join y at (4, 3) and x meet y at (1, 1); the join and the meet are in color.")


@figure("a14-ogh-l-group", size=(2.8, 2.2), alt=ALT)
def lgroup(c):
    s = 0.55
    c.grid(0, 5 * s, 0, 4 * s, step=s)
    c.polygon([(1 * s, 1 * s), (4 * s, 1 * s), (4 * s, 3 * s), (1 * s, 3 * s)], color="muted", width=0.5,
              dash="dashed")
    c.point((X[0] * s, X[1] * s), "x", pos="above left", r=1.8, size="scriptsize")
    c.point((Y[0] * s, Y[1] * s), "y", pos="below right", r=1.8, size="scriptsize")
    c.point((J[0] * s, J[1] * s), r"x \vee y", pos="above right", r=1.8, color="accent", size="scriptsize")
    c.point((M[0] * s, M[1] * s), r"x \wedge y", pos="below left", r=1.8, color="accent", size="scriptsize")
