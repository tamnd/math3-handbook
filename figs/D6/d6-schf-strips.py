"""D6, Chapter 4, fig:schf-strips. The horizontal strips of two cells on the shape (2, 1).

The program lists the partitions lambda of 5 that contain (2, 1), keeps those for which lambda/(2, 1) has no two cells
in one column, and checks that they are (4, 1), (3, 2), (3, 1, 1) and (2, 2, 1).
"""

from mhb.figlib import FULL, figure, tint

MU = (2, 1)


def partitions(n, top=None):
    top = n if top is None else top
    if n == 0:
        yield ()
        return
    for k in range(min(n, top), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def cells(lam):
    return {(i, j) for i, r in enumerate(lam) for j in range(r)}


MUC = cells(MU)
STRIPS = []
for lam in partitions(5):
    skew = cells(lam) - MUC
    if MUC <= cells(lam) and len({j for _, j in skew}) == len(skew):
        STRIPS.append(lam)
assert STRIPS == [(4, 1), (3, 2), (3, 1, 1), (2, 2, 1)]

B = 0.27
STEP = 4 * B + 0.3

ALT = ("Four Young diagrams in a row, labeled (4, 1), (3, 2), (3, 1, 1) and (2, 2, 1). In each one the cells of "
       "(2, 1), two in row 1 and one in row 2, are white, and two more cells are shaded. In (4, 1) the shaded cells "
       "end row 1; in (3, 2) one ends row 1 and one ends row 2; in (3, 1, 1) one ends row 1 and one is row 3; in "
       "(2, 2, 1) one ends row 2 and one is row 3. No two shaded cells share a column.")


@figure("d6-schf-strips", size=(FULL, 1.3), alt=ALT)
def strips(c):
    for k, lam in enumerate(STRIPS):
        x0 = k * STEP
        for (i, j) in sorted(cells(lam)):
            x, y = x0 + j * B, -i * B
            c.polygon([(x, y), (x + B, y), (x + B, y - B), (x, y - B)], width=0.6,
                      fill=None if (i, j) in MUC else tint("accent", 0.6))
        c.label((x0 + lam[0] * B / 2, -3 * B - 0.2), "(" + ", ".join(map(str, lam)) + ")", pos="center", size="small")
