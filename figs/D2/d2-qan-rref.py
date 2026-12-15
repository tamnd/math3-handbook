"""D2, Chapter 4, fig:qan-rref. The six shapes of a 2 x 4 matrix in reduced echelon form of rank 2.

For each set {i, j} of pivot columns the pivots are 1, the entries forced to 0 are left blank, and the free entries
are coloured stars. The free entries of each shape, pushed to the right, form the Ferrers diagram of a partition in a
2 x 2 box. The method: the program builds the shape of each pivot set from the definition of the reduced echelon form,
counts the free entries (4, 3, 2, 2, 1, 0), and checks that 2^(free) summed over the shapes is 35, the number of
2-subspaces of F_2^4, while 3^(free) gives 130 for F_3^4.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style, tint

N, K = 4, 2


def shape(piv):
    """The entries of a k x n matrix in reduced echelon form with the pivot columns piv: '1', '0' or '*'."""
    m = [["0"] * N for _ in range(K)]
    for r, c in enumerate(piv):
        m[r][c] = "1"
        for c2 in range(c + 1, N):
            if c2 not in piv:
                m[r][c2] = "*"
    return m


SHAPES = [(piv, shape(piv)) for piv in combinations(range(N), K)]
FREE = [sum(row.count("*") for row in m) for _, m in SHAPES]
assert FREE == [4, 3, 2, 2, 1, 0]
assert sum(2 ** f for f in FREE) == 35 and sum(3 ** f for f in FREE) == 130

ALT = ("Six small 2 by 4 matrices in a row. Each has two entries 1 at its pivots, stars in the free places, and blanks "
       "for the zeros. The pivot columns are 12, 13, 14, 23, 24 and 34, with 4, 3, 2, 2, 1 and 0 stars. Under each "
       "matrix the count of matrices over F_q, q to the power of the number of stars.")


@figure("d2-qan-rref", size=(FULL, 1.0), alt=ALT)
def rref(c):
    for t, ((piv, m), f) in enumerate(zip(SHAPES, FREE)):
        ox = t * 5.4
        for r in range(K):
            for col in range(N):
                x, y = ox + col, -r
                e = m[r][col]
                if e == "*":
                    c.polygon([(x - 0.45, y - 0.42), (x + 0.45, y - 0.42), (x + 0.45, y + 0.42),
                               (x - 0.45, y + 0.42)], fill=tint("accent", 0.4), color="light", width=style.CTRL)
                    c.label((x, y), r"\ast", pos="center", size="footnotesize")
                elif e == "1":
                    c.label((x, y), "1", pos="center", size="footnotesize")
        c.segment((ox - 0.6, 0.5), (ox - 0.6, -1.5), color="ink", width=style.CTRL)
        c.segment((ox + N - 0.4, 0.5), (ox + N - 0.4, -1.5), color="ink", width=style.CTRL)
        c.label((ox + 1.5, -2.2), rf"q^{{{f}}}" if f > 1 else ("q" if f == 1 else "1"), pos="center",
                size="footnotesize")
