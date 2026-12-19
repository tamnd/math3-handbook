"""A6, Chapter 11, fig:artw-left-ideals. The left ideals of M_2(F_2) and the lines of the row space F_2^2.

A matrix is a 4-tuple (a, b, c, d) of rows (a, b) and (c, d) over F_2. The program lists the 67 subspaces of F_2^4,
keeps those that are closed under left multiplication by the 16 matrices, and finds 5 left ideals: 0, M_2(F_2), and
three of 4 elements. Each of the three is the set of matrices whose rows lie in one of the three lines W of F_2^2,
the line drawn in the same colour on the left.
"""

from itertools import product

from mhb.figlib import FULL, figure

MATS = list(product((0, 1), repeat=4))


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return ((a * e + b * g) % 2, (a * f + b * h) % 2, (c * e + d * g) % 2, (c * f + d * h) % 2)


def add(x, y):
    return tuple((p + q) % 2 for p, q in zip(x, y))


def span(vs):
    s = {(0, 0, 0, 0)}
    for v in vs:
        s |= {add(v, w) for w in s}
    return frozenset(s)


SUBSPACES = {span(vs) for k in range(5) for vs in product(MATS, repeat=k)}
assert len(SUBSPACES) == 67
LEFT = [L for L in SUBSPACES if all(mul(r, x) in L for r in MATS for x in L)]
assert sorted(len(L) for L in LEFT) == [1, 4, 4, 4, 16]
LINES = [(1, 0), (0, 1), (1, 1)]
for w in LINES:
    LW = frozenset(m for m in MATS if all(row in ((0, 0), w) for row in (m[:2], m[2:])))
    assert LW in LEFT

ALT = ("Left: the four points of the plane over F 2, at 0 0, 1 0, 0 1 and 1 1, with the three lines through 0 drawn "
       "in three colours. Right: the three left ideals of M 2 of F 2 with four elements, in the same colours: the "
       "matrices with rows a 0 and b 0, the matrices with rows 0 a and 0 b, and the matrices with rows a a and b b.")

COL = ["series1", "series2", "series3"]
TEX = [r"\begin{bmatrix} a & 0 \\ b & 0 \end{bmatrix}", r"\begin{bmatrix} 0 & a \\ 0 & b \end{bmatrix}",
       r"\begin{bmatrix} a & a \\ b & b \end{bmatrix}"]
WTEX = [r"W = \langle (1, 0) \rangle", r"W = \langle (0, 1) \rangle", r"W = \langle (1, 1) \rangle"]


@figure("a6-artw-left-ideals", size=(FULL, 2.2), alt=ALT)
def left_ideals(c):
    s = 1.3
    for w, col in zip(LINES, COL):
        c.path([(0, 0), (w[0] * s, w[1] * s)], color=col, width=1.4)
    for p in product((0, 1), repeat=2):
        c.point((p[0] * s, p[1] * s), rf"({p[0]}, {p[1]})", pos="below" if p[1] == 0 else "above", size="scriptsize")
    for i, (tex, wt, col) in enumerate(zip(TEX, WTEX, COL)):
        x = 2.9 + 1.75 * i
        c.label((x, 0.95), tex, pos="center", color=col, size="footnotesize", box=(1.2, 0.75))
        c.label((x, 0.05), wt, pos="center", color=col, size="scriptsize")
