"""F14, Chapter 9, fig:rphf-d4-q8. One character table with two groups, and the squares of their classes.

The program builds D_4 and Q_8 from 2 x 2 matrices, finds their classes in the order of the columns, computes the
characters, and checks that the two tables agree and that the maps of squares are the arrows of the picture.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

from _f14 import Diagram

ONE = np.eye(2, dtype=complex)
R, S = np.array([[0, -1], [1, 0]], complex), np.array([[1, 0], [0, -1]], complex)
I, J = np.array([[1j, 0], [0, -1j]]), np.array([[0, -1], [1, 0]], complex)
key = lambda m: tuple(np.round(m, 6).flatten())


def group(a, b):
    """All products of two matrices, a dict from the key to the matrix."""
    out, new = {key(ONE): ONE}, [ONE]
    while new:
        new = [m @ x for m in new for x in (a, b) if key(m @ x) not in out]
        out.update({key(m): m for m in new})
    return out


def data(a, b):
    """The classes of 1, a^2, a, b, ab, the characters on them, and the class of the squares of each class."""
    g = group(a, b)
    assert len(g) == 8
    cls = [{key(h @ m @ np.linalg.inv(h)) for h in g.values()} for m in (ONE, a @ a, a, b, a @ b)]
    assert [len(c) for c in cls] == [1, 1, 2, 2, 2] and len(set().union(*cls)) == 8
    where = {k: i for i, c in enumerate(cls) for k in c}
    lines = []
    for p in (1, -1):
        for q in (1, -1):                              # a goes to p and b to q; check that this is a homomorphism
            val = {0: 1, 1: 1, 2: p, 3: q, 4: p * q}
            f = {k: val[where[k]] for k in g}
            assert all(f[key(x @ y)] == f[key(x)] * f[key(y)] for x in g.values() for y in g.values())
            lines.append([val[i] for i in range(5)])
    plane = [int(round(np.trace(g[next(iter(c))]).real)) for c in cls]
    squares = [{where[key(g[k] @ g[k])] for k in c} for c in cls]
    assert all(len(s) == 1 for s in squares)
    return lines + [plane], [s.pop() for s in squares]


TABLE, SQ_D = data(R, S)
OTHER, SQ_Q = data(I, J)
assert TABLE == OTHER and TABLE[4] == [2, -2, 0, 0, 0]
assert SQ_D == [0, 0, 1, 0, 0] and SQ_Q == [0, 0, 1, 1, 1]
NAMES = (("D_4", ["1", "r^2", "r", "s", "rs"], SQ_D), ("Q_8", ["1", "-1", "i", "j", "k"], SQ_Q))

ALT = ("Left: a character table with five columns and five rows. Above the columns stand two rows of names, 1, r^2, r, s, "
       "rs for D_4 and 1, -1, i, j, k for Q_8. The rows are 1, 1, 1, 1, 1, then 1, 1, 1, -1, -1, then 1, 1, -1, 1, -1, "
       "then 1, 1, -1, -1, 1, and 2, -2, 0, 0, 0. Right: the five classes of each group with an arrow from each class "
       "to the class of its squares. For D_4 the arrow of r goes to r^2, and all others go to 1. For Q_8 the arrows of "
       "i, j and k go to -1, and those of 1 and -1 go to 1.")


@figure("f14-rphf-d4-q8", size=(FULL, 2.55), alt=ALT)
def table(a):
    w, h = 0.95, 0.52
    x0 = 1.1
    for k, (name, classes, _) in enumerate(NAMES):
        y = 6.75 * h - k * h
        a.label((0.2, y), name, pos="center", size="small", color="accent")
        for i, c in enumerate(classes):
            a.label((x0 + (i + 0.5) * w, y), c, pos="center", size="small", color="accent")
    a.path([(-0.2, 5.15 * h), (x0 + 5 * w, 5.15 * h)], color="ink", width=style.CONSTR)
    a.path([(x0 - 0.25, -0.1), (x0 - 0.25, 7.2 * h)], color="ink", width=style.CONSTR)
    for r, row in enumerate(TABLE):
        y = (4.5 - r) * h
        a.label((0.2, y), ["1", "L_1", "L_2", "L_3", "V"][r], pos="center", size="small")
        for i, v in enumerate(row):
            a.label((x0 + (i + 0.5) * w, y), str(v), pos="center", size="small")

    for y, (name, classes, squares) in zip((2.35, 0.25), NAMES):
        d = Diagram(a)
        a.label((7.1, y), name, pos="center", size="small", color="accent")
        for i, c in enumerate(classes):
            d.obj(str(i), (8.2 + 1.1 * i, y), c)
        for i, j in enumerate(squares):
            if i == j:
                d.loop("0", angle=90.0)
            else:
                d.arr(str(i), str(j), bend=0.0 if i - j == 1 else -0.32)
