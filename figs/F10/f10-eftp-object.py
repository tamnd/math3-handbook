"""F10, Chapter 11, fig:eftp-object. A partial equality and a functional relation, by which cells are nonempty.

Only the pattern of empty and nonempty sets is drawn. On X = {x1, x2, x3, x4} the partial equality delta has
delta(x1, x2) nonempty, so x1 and x2 are equal in the object, x3 stands alone, and E(x4) = delta(x4, x4) is empty, so
x4 does not exist. On Y = {y1, y2} the equality is the diagonal. The relation F sends x1 and x2 to y1 and x3 to y2.
The program checks the pattern of each law: delta is symmetric and transitive, F is strict, extensional, single-valued
and total, each read as a statement about nonempty cells.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

X = ["x_1", "x_2", "x_3", "x_4"]
Y = ["y_1", "y_2"]
CLASS = {"x_1": 0, "x_2": 0, "x_3": 1, "x_4": None}
D = {(u, v): CLASS[u] is not None and CLASS[u] == CLASS[v] for u in X for v in X}
DY = {(u, v): u == v for u in Y for v in Y}
F = {(u, v): CLASS[u] is not None and v == Y[CLASS[u]] for u in X for v in Y}

for u, v, w in product(X, repeat=3):
    assert D[u, v] == D[v, u]
    assert not (D[u, v] and D[v, w]) or D[u, w]
for u, v in product(X, Y):
    if F[u, v]:
        assert D[u, u] and DY[v, v]
for u, u2, v, v2 in product(X, X, Y, Y):
    if D[u, u2] and DY[v, v2] and F[u, v]:
        assert F[u2, v2]
    if F[u, v] and F[u, v2]:
        assert DY[v, v2]
for u in X:
    if D[u, u]:
        assert any(F[u, v] for v in Y)

ALT = ("Two grids of cells; a shaded cell holds a nonempty set of realizers, a white cell the empty set. Left, the "
       "partial equality on x1 to x4: the cells for x1 and x2 against x1 and x2 are shaded, the cell for x3 against "
       "x3 is shaded, and the row and column of x4 are white. Right, the functional relation from x1 to x4 into y1 "
       "and y2: x1 and x2 meet y1, x3 meets y2, and the row of x4 is white.")


def grid(c, rows, cols, val):
    for i, r in enumerate(rows):
        c.label((-0.45, len(rows) - i - 0.5), r, pos="center", size="scriptsize")
        for j, s in enumerate(cols):
            y0 = len(rows) - i - 1
            c.path([(j, y0), (j + 1, y0), (j + 1, y0 + 1), (j, y0 + 1)], closed=True, color="muted", width=0.4,
                   fill=tint("accent", 0.55) if val[r, s] else None)
    for j, s in enumerate(cols):
        c.label((j + 0.5, len(rows) + 0.4), s, pos="center", size="scriptsize")


@figure("f10-eftp-object", size=(FULL * 0.75, 1.9), panels=2, share=True, alt=ALT)
def obj(a, b):
    a.view(-1.0, 4.4, -0.3, 4.9)
    grid(a, X, X, D)
    a.caption = "$\\delta(x, x')$"
    b.view(-1.0, 4.4, -0.3, 4.9)
    grid(b, X, Y, F)
    b.caption = "$F(x, y)$"
