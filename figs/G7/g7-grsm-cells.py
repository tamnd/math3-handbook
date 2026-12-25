"""G7, Chapter 10, fig:grsm-cells. The six reduced echelon forms of Gr(2, 4) and the order of the closures.

The program computes the number of free entries of each form, and checks over F_2 and F_3 that the forms give all planes
of k^4 exactly once. The segments are the steps in which one pivot moves one column to the right.
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure, style

CELLS = list(combinations(range(4), 2))


def free(I):
    return [(r, c) for r, i in enumerate(I) for c in range(4) if c > i and c not in I]


DIM = {I: len(free(I)) for I in CELLS}
assert DIM == {I: sum(i < j for i in I for j in range(4) if j not in I) for I in CELLS}
assert DIM == {(0, 1): 4, (0, 2): 3, (0, 3): 2, (1, 2): 2, (1, 3): 1, (2, 3): 0}
for q, total in ((2, 35), (3, 130)):
    spaces = set()
    for I in CELLS:
        for v in product(range(q), repeat=DIM[I]):
            m = [[int(c == i) for c in range(4)] for i in I]
            for (r, c), a in zip(free(I), v):
                m[r][c] = a
            spaces.add(frozenset(tuple((s * x + t * y) % q for x, y in zip(*m)) for s in range(q) for t in range(q)))
    assert len(spaces) == total == sum(q ** d for d in DIM.values())
STEPS = [(I, J) for I in CELLS for J in CELLS if DIM[J] == DIM[I] - 1 and all(a <= b for a, b in zip(I, J))]
assert len(STEPS) == 6

W, H, DY = 2.0, 1.0, 1.62                                   # the size of a matrix and the step from row to row
X = {(0, 1): 0.0, (0, 2): 0.0, (0, 3): -1.75, (1, 2): 1.75, (1, 3): 0.0, (2, 3): 0.0}
ALT = ("Six small matrices with two rows and four columns, on five levels with the numbers 4, 3, 2, 1 and 0. The pivots "
       "are in shaded columns. The top matrix has pivots in the columns 0 and 1 and four stars. The bottom matrix has "
       "pivots in the columns 2 and 3 and no star. There are two matrices on the middle level, and segments join "
       "neighbouring levels.")


@figure("g7-grsm-cells", size=(FULL * 0.82, 3.6), alt=ALT)
def cells(cv):
    for I, J in STEPS:
        cv.segment((X[I], DIM[I] * DY - H / 2), (X[J], DIM[J] * DY + H / 2), color="muted", width=style.VECTOR)
    for I in CELLS:
        x0, y0 = X[I] - W / 2, DIM[I] * DY - H / 2
        s = W / 4
        for c in range(4):
            if c in I:
                cv.region([(x0 + c * s, y0), (x0 + c * s + s, y0), (x0 + c * s + s, y0 + H), (x0 + c * s, y0 + H)],
                          color="accent", k=0.8)
            for r in range(2):
                star = (r, c) in free(I)
                cv.label((x0 + (c + 0.5) * s, y0 + H * (0.75 - r / 2)), "*" if star else str(int(I[r] == c)),
                         pos="center", color="accent" if star else "ink", size="small")
        cv.polygon([(x0, y0), (x0 + W, y0), (x0 + W, y0 + H), (x0, y0 + H)], color="muted", width=style.CONSTR)
        cv.label((x0 + W + 0.08, y0 + H / 2), "C_{%d%d}" % I, pos="right")
    for d in range(5):
        cv.label((-4.3, d * DY), str(d), pos="center", color="muted")
    cv.view(-4.6, 4.6, -0.65, 4 * DY + 0.65)
