"""G7, Chapter 10, fig:grsm-chart. The matrices of the charts p01 != 0 and p13 != 0 of Gr(2, 4).

The program checks, for a matrix with both minors different from 0, that it has one form in each chart, and that the two
forms have the same row space.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style

M = [[Fr(v) for v in row] for row in ((1, 0, 2, 3), (0, 1, 5, 7))]
minor = lambda m, i, j: m[0][i] * m[1][j] - m[0][j] * m[1][i]


def normal(m, i, j):
    """The matrix with the same row space whose columns i and j are the unit matrix."""
    d = minor(m, i, j)
    a, b, c, e = m[0][i], m[0][j], m[1][i], m[1][j]
    return [[(e * x - b * y) / d for x, y in zip(*m)], [(a * y - c * x) / d for x, y in zip(*m)]]


for I in ((0, 1), (1, 3)):
    assert minor(M, *I) != 0
    N = normal(M, *I)
    assert [[N[r][c] for c in I] for r in (0, 1)] == [[1, 0], [0, 1]]
    ratio = {minor(N, i, j) / minor(M, i, j) for i in range(4) for j in range(i) if minor(M, i, j)}
    assert len(ratio) == 1                                  # proportional minors: the same row space

ALT = ("Two matrices with two rows and four columns, numbered 0 to 3. In the left one the columns 0 and 1 are shaded and "
       "hold the unit matrix. In the right one these are the columns 1 and 3. The other four entries of each matrix are "
       "stars.")


@figure("g7-grsm-chart", size=(FULL * 0.72, 1.45), panels=2, alt=ALT)
def chart(cs):
    for cv, I in zip(cs, ((0, 1), (1, 3))):
        for c in I:
            cv.region([(c, 0), (c + 1, 0), (c + 1, 2), (c, 2)], color="accent", k=0.8)
        for c in range(4):
            cv.label((c + 0.5, 2.32), str(c), pos="center", color="muted")
            for r in range(2):
                free = c not in I
                tex = "*" if free else str(int(I.index(c) == r))
                cv.label((c + 0.5, 1.5 - r), tex, pos="center", color="accent" if free else "ink")
        for x in range(5):
            cv.segment((x, 0), (x, 2), color="muted", width=style.CONSTR)
        for y in range(3):
            cv.segment((0, y), (4, y), color="muted", width=style.CONSTR)
        cv.label((2, -0.42), "p_{%d%d} \\ne 0" % I, pos="center")
        cv.view(-0.3, 4.3, -0.8, 2.6)
