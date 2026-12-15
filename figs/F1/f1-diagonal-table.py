"""F1, Chapter 10, fig:diagonal-table. Cantor's diagonal argument as a table of 0s and 1s.

Row k is the start of the sequence f(k), for k = 0, ..., 5, and the columns are the places 0, ..., 7. The diagonal
entries f(k)_k are shaded. The row d below the table is d_k = 1 - f(k)_k. The method: the program computes d from
the table and checks that d differs from row k in column k for each k, so that d is none of the rows.
"""

from mhb.figlib import figure, style

ROWS = [[0, 1, 1, 0, 1, 0, 0, 1],
        [1, 1, 0, 1, 0, 0, 1, 0],
        [0, 0, 0, 1, 1, 1, 0, 1],
        [1, 0, 1, 1, 0, 1, 1, 0],
        [0, 1, 0, 0, 0, 1, 0, 1],
        [1, 1, 1, 0, 1, 1, 0, 0]]
N, M = len(ROWS), len(ROWS[0])
D = [1 - ROWS[k][k] for k in range(N)]
for k in range(N):
    assert D[k] != ROWS[k][k]

ALT = ("A table with six rows f(0) to f(5) and eight columns 0 to 7 of zeros and ones; the diagonal entries are "
       "shaded. Below the table a row d holds the six diagonal entries with 0 and 1 exchanged.")

S = 0.34


def box(c, x, y, k):
    c.region([(x - S / 2 + 0.03, y - S / 2 + 0.03), (x + S / 2 - 0.03, y - S / 2 + 0.03),
              (x + S / 2 - 0.03, y + S / 2 - 0.03), (x - S / 2 + 0.03, y + S / 2 - 0.03)], k=k)


@figure("f1-diagonal-table", size=(3.6, 2.6), alt=ALT)
def table(c):
    for j in range(M):
        c.label((j * S, S * 0.85), str(j), pos="center", color="muted", size="footnotesize")
    for i, row in enumerate(ROWS):
        y = -i * S
        c.label((-S * 1.1, y), f"f({i})", pos="center")
        for j, v in enumerate(row):
            if i == j:
                box(c, j * S, y, 0.7)
            c.label((j * S, y), str(v), pos="center")
        c.label((M * S, y), r"\cdots", pos="center", color="muted")
    yd = -(N + 0.7) * S
    c.label((-S * 1.1, yd), "d", pos="center", color="accent")
    for j in range(N):
        box(c, j * S, yd, 0.88)
        c.label((j * S, yd), str(D[j]), pos="center", color="accent")
    c.label((N * S, yd), r"\cdots", pos="center", color="accent")
    top, bot = S / 2, -(N - 0.5) * S
    c.segment((-S / 2, top), (-S / 2, bot), color="muted", width=style.CONSTR)
    c.segment((-S / 2, top), ((M - 0.5) * S, top), color="muted", width=style.CONSTR)
