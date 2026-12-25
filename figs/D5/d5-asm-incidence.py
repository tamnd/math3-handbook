"""D5, Chapter 11, fig:asm-incidence. The incidence matrix M of the seven lines and the product of M and its transpose.

The rows of M are the points 1 to 7 and the columns are the lines a to g. The program multiplies the matrices and
checks that the product has 3 on the diagonal and 1 in all other cells.
"""

from itertools import combinations

from mhb.figlib import figure, tint

LINES = [t for t in combinations(range(1, 8), 3) if t[0] ^ t[1] ^ t[2] == 0]
M = [[int(x in t) for t in LINES] for x in range(1, 8)]
PRODUCT = [[sum(a * b for a, b in zip(r, s)) for s in M] for r in M]
assert len(LINES) == 7 and PRODUCT == [[3 if i == j else 1 for j in range(7)] for i in range(7)]

ALT = ("Left: the matrix M with the rows 1 to 7 and the columns a to g. The black cells of the rows are 1: a, b, c; "
       "2: a, d, e; 3: a, f, g; 4: b, d, f; 5: b, e, g; 6: c, d, g; 7: c, e, f. Right: the product of M and its transpose, a "
       "matrix of 7 by 7 cells with 3 on the diagonal and 1 in all other cells.")


def cell(i, j):
    return [(j, -i), (j + 1, -i), (j + 1, 1 - i), (j, 1 - i)]


@figure("d5-asm-incidence", size=(5.0, 2.45), aspect="equal", panels=2, alt=ALT)
def incidence(left, right):
    for i in range(7):
        for j in range(7):
            left.polygon(cell(i, j), color="muted", width=0.5, fill="ink" if M[i][j] else "white")
            right.polygon(cell(i, j), color="muted", width=0.5, fill=tint("accent", 0.6) if i == j else "white")
            right.label((j + 0.5, 0.5 - i), str(PRODUCT[i][j]), pos="center", size="footnotesize", gap=0)
        for c in (left, right):
            c.label((-0.15, 0.5 - i), str(i + 1), pos="left", size="footnotesize", color="muted")
        left.label((i + 0.5, 1.05), "abcdefg"[i], pos="above", size="footnotesize", color="muted")
        right.label((i + 0.5, 1.05), str(i + 1), pos="above", size="footnotesize", color="muted")
    left.caption = "$M$"
    right.caption = r"$M M^{\mathsf T}$"
