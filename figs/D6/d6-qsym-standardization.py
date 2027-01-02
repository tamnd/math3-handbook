"""D6, Chapter 5, fig:qsym-standardization. The standardization of a skew tableau of shape (4, 3)/(2).

The tableau U has row 1 equal to 1 2 in columns 3 and 4, and row 2 equal to 1 1 3 in columns 1 to 3. The program
numbers the cells by entry and, for equal entries, from left to right. It checks that the result T has rows 3 4 and
1 2 5, that T is standard, that its descent set is {4}, and that the entries of U read in the order of T are
1, 1, 1, 2, 3.
"""

from mhb.figlib import FULL, figure

U = {(0, 2): 1, (0, 3): 2, (1, 0): 1, (1, 1): 1, (1, 2): 3}
ORDER = sorted(U, key=lambda c: (U[c], c[1]))
T = {c: k + 1 for k, c in enumerate(ORDER)}
assert [T[(0, 2)], T[(0, 3)]] == [3, 4] and [T[(1, 0)], T[(1, 1)], T[(1, 2)]] == [1, 2, 5]
assert all(T[(i, j)] < T[(i, j + 1)] for (i, j) in T if (i, j + 1) in T)
assert all(T[(i, j)] < T[(i + 1, j)] for (i, j) in T if (i + 1, j) in T)
POS = {v: c for c, v in T.items()}
assert [k for k in range(1, 5) if POS[k + 1][0] > POS[k][0]] == [4]
assert [U[POS[k]] for k in range(1, 6)] == [1, 1, 1, 2, 3]

B = 0.36
SHIFT = 4 * B + 1.0
MU = [(0, 0), (0, 1)]

ALT = ("Two copies of the skew shape with rows of 4 and 3 cells, the first two cells of row 1 removed and drawn "
       "dashed. Left, labeled U: row 1 holds 1 2 and row 2 holds 1 1 3. An arrow labeled std points to the right "
       "copy, labeled T: row 1 holds 3 4 and row 2 holds 1 2 5.")


@figure("d6-qsym-standardization", size=(FULL, 1.3), alt=ALT)
def standardization(c):
    for filling, x0, word in ((U, 0.0, "U"), (T, SHIFT, "T")):
        for (i, j) in MU:
            x, y = x0 + j * B, -i * B
            c.polygon([(x, y), (x + B, y), (x + B, y - B), (x, y - B)], width=0.5, color="muted", dash="dashed")
        for (i, j), v in filling.items():
            x, y = x0 + j * B, -i * B
            c.polygon([(x, y), (x + B, y), (x + B, y - B), (x, y - B)], width=0.6)
            c.label((x + B / 2, y - B / 2), str(v), pos="center", size="small")
        c.label((x0 + 2 * B, -2 * B - 0.14), word, pos="center", size="small")
    c.arrow((4 * B + 0.25, -B), (SHIFT - 0.25, -B), width=0.6, label=r"\operatorname{std}", at=0.5, pos="above")
