"""A8, Chapter 1, fig:rgal-triangular. The matrix A = [[1, 1], [0, 1]] acting on the plane over F_2.

The program lists the four points of F_2^2 and the three lines through 0, and checks that A^2 = I over F_2, that A
fixes 00 and 10 and swaps 01 and 11, that A keeps the line {00, 10} and swaps the lines {00, 01} and {00, 11}, so
that no line is an invariant complement of {00, 10}.
"""

from itertools import product

from mhb.figlib import FULL, figure


def apply(v):
    """A v over F_2, with A = [[1, 1], [0, 1]]."""
    return ((v[0] + v[1]) % 2, v[1])


PTS = list(product((0, 1), repeat=2))
assert all(apply(apply(v)) == v for v in PTS)
assert [v for v in PTS if apply(v) == v] == [(0, 0), (1, 0)]
assert apply((0, 1)) == (1, 1) and apply((1, 1)) == (0, 1)
LINES = [frozenset({(0, 0), w}) for w in ((1, 0), (0, 1), (1, 1))]
image = [frozenset(apply(v) for v in L) for L in LINES]
assert image == [LINES[0], LINES[2], LINES[1]]
assert [L for L in LINES[1:] if frozenset(apply(v) for v in L) == L] == []

ALT = ("The four points 00, 10, 01 and 11 of the plane over F 2 at the corners of a square. The line from 00 to 10 is "
       "drawn in one color and marked invariant. The lines from 00 to 01 and from 00 to 11 are drawn in two other "
       "colors. A curved arrow with heads at both ends joins 01 and 11 and is labeled A. To the right is the matrix A "
       "with rows 1 1 and 0 1, and A squared equals I.")

COL = ["series1", "series2", "series3"]


def name(v):
    return f"{v[0]}{v[1]}"


@figure("a8-rgal-triangular", size=(FULL, 1.7), alt=ALT)
def triangular(c):
    s = 2.0
    for (_, w), col in zip([tuple(sorted(L)) for L in LINES], COL):
        c.path([(0, 0), (w[0] * s, w[1] * s)], color=col, width=1.4)
    c.text((s / 2, -0.3), "invariant", color="series1", size="footnotesize")
    for v in PTS:
        c.point((v[0] * s, v[1] * s), name(v), pos={(0, 0): "below left", (1, 0): "below right", (0, 1): "left", (1, 1): "right"}[v], size="footnotesize")
    arc = [(s * t, s + 0.55 * 4 * t * (1 - t)) for t in [k / 30 for k in range(1, 30)]]
    c.path(arc, color="ink", width=0.8, arrow="<->")
    c.label((s / 2, s + 0.55), "A", pos="above", size="footnotesize")
    c.label((4.6, 1.2), r"A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}", pos="center", size="footnotesize",
            box=(2.2, 0.8))
    c.label((4.6, 0.3), r"A^2 = I \text{ over } \mathbb{F}_2", pos="center", size="footnotesize")
