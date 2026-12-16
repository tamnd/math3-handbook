"""D2, Chapter 5, fig:ptid-opening. The 22 partitions of 8 as Ferrers diagrams, coloured by their number of parts.

The method: the program lists the partitions of 8, checks that there are 22 and that the numbers with 1 to 8 parts
are 1, 4, 5, 5, 3, 2, 1, 1, sorts them by the number of parts, and places them in rows from left to right. The
colour gets darker as the number of parts grows.
"""

from mhb.figlib import FULL, figure, style, tint


def parts(n, top=None):
    top = n if top is None else top
    if n == 0:
        yield []
        return
    for a in range(min(n, top), 0, -1):
        for rest in parts(n - a, a):
            yield [a] + rest


N = 8
P = sorted(parts(N), key=lambda lam: (len(lam), [-a for a in lam]))
assert len(P) == 22
assert [sum(1 for lam in P if len(lam) == k) for k in range(1, 9)] == [1, 4, 5, 5, 3, 2, 1, 1]

# Rows of the layout, and the shade of each number of parts.
ROWS = [[lam for lam in P if len(lam) <= 2], [lam for lam in P if len(lam) == 3],
        [lam for lam in P if len(lam) == 4], [lam for lam in P if len(lam) >= 5]]
assert sum(len(r) for r in ROWS) == 22
SHADE = {k: 0.8 - 0.09 * (k - 1) for k in range(1, 9)}

ALT = ("The 22 partitions of 8 drawn as Ferrers diagrams of unit squares, in four rows. The first row holds the one "
       "partition with one part and the four with two parts, the second the five with three parts, the third the "
       "five with four parts, and the last the seven with five to eight parts. The squares get darker as the number "
       "of parts grows.")


@figure("d2-ptid-opening", size=(FULL, 2.9), alt=ALT)
def opening(c):
    y = 0
    for row in ROWS:
        x = 0
        h = max(len(lam) for lam in row)
        for lam in row:
            for i, a in enumerate(lam):
                for j in range(a):
                    c.polygon([(x + j, y - i), (x + j + 1, y - i), (x + j + 1, y - i - 1), (x + j, y - i - 1)],
                              fill=tint("accent", SHADE[len(lam)]), color="ink", width=style.CTRL)
            x += lam[0] + 1.2
        y -= h + 1.0
