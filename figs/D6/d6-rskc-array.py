"""D6, Chapter 6, fig:rskc-array. A matrix, its two-line array and its pair of tableaux (thm:rskc-rsk).

The matrix A has the rows 1 0 1, 1 1 0 and 0 1 1. The program lists the pairs (i, j), each a_ij times, in
lexicographic order, inserts the bottom line by row insertion and records the top line. It checks the array
1 1 2 2 3 3 over 1 3 1 2 2 3, the tableaux P = 1 1 2 2 3 | 3 and Q = 1 1 2 3 3 | 2, that both are semistandard, that
the weight of P is the list of the column sums of A and that the weight of Q is the list of the row sums.
"""

from mhb.figlib import FULL, figure

A = [[1, 0, 1], [1, 1, 0], [0, 1, 1]]


def insert(rows, x):
    rows = [list(r) for r in rows]
    for r in range(len(rows) + 1):
        if r == len(rows):
            rows.append([x])
            return rows, r
        row = rows[r]
        c = next((k for k, v in enumerate(row) if v > x), len(row))
        if c == len(row):
            row.append(x)
            return rows, r
        row[c], x = x, row[c]
    raise AssertionError("unreachable")


def semistandard(rows):
    shape_ok = all(len(rows[i]) >= len(rows[i + 1]) for i in range(len(rows) - 1))
    rows_ok = all(r[j] <= r[j + 1] for r in rows for j in range(len(r) - 1))
    cols_ok = all(rows[i][j] < rows[i + 1][j] for i in range(len(rows) - 1) for j in range(len(rows[i + 1])))
    return shape_ok and rows_ok and cols_ok


PAIRS = sorted((i + 1, j + 1) for i in range(3) for j in range(3) for _ in range(A[i][j]))
TOP = [i for i, _ in PAIRS]
BOTTOM = [j for _, j in PAIRS]
P, Q = [], []
for i, j in PAIRS:
    P, r = insert(P, j)
    if r == len(Q):
        Q.append([])
    Q[r].append(i)
assert TOP == [1, 1, 2, 2, 3, 3] and BOTTOM == [1, 3, 1, 2, 2, 3]
assert P == [[1, 1, 2, 2, 3], [3]] and Q == [[1, 1, 2, 3, 3], [2]]
assert semistandard(P) and semistandard(Q)
for v in (1, 2, 3):
    assert sum(row.count(v) for row in P) == sum(A[i][v - 1] for i in range(3))   # column sums
    assert sum(row.count(v) for row in Q) == sum(A[v - 1])                          # row sums

ALT = ("Three parts from left to right, joined by two arrows. Left: the matrix A with the rows 1 0 1, 1 1 0 and "
       "0 1 1. Middle: its two-line array, with the top line 1 1 2 2 3 3 and the bottom line 1 3 1 2 2 3. Right: "
       "two tableaux, P with the rows 1 1 2 2 3 and 3, and below it Q with the rows 1 1 2 3 3 and 2.")


@figure("d6-rskc-array", size=(FULL, 1.5), alt=ALT)
def array(c):
    # the matrix, with brackets
    for i in range(3):
        for j in range(3):
            c.label((0.5 + j, -0.5 - i), str(A[i][j]), pos="center", size="small")
    for x0, d in ((0.0, 0.25), (3.0, -0.25)):
        c.segment((x0, 0.0), (x0, -3.0), width=0.8)
        c.segment((x0, 0.0), (x0 + d, 0.0), width=0.8)
        c.segment((x0, -3.0), (x0 + d, -3.0), width=0.8)
    c.label((-0.7, -1.5), "A", pos="center", size="small")
    c.arrow((3.5, -1.5), (4.9, -1.5))
    # the two-line array, with brackets
    ax = 5.6
    for k, (i, j) in enumerate(PAIRS):
        c.label((ax + 0.75 * k, -1.0), str(i), pos="center", size="small")
        c.label((ax + 0.75 * k, -2.0), str(j), pos="center", size="small")
    right = ax + 0.75 * (len(PAIRS) - 1) + 0.45
    for x0, d in ((ax - 0.45, 0.25), (right, -0.25)):
        c.segment((x0, -0.5), (x0, -2.5), width=0.8)
        c.segment((x0, -0.5), (x0 + d, -0.5), width=0.8)
        c.segment((x0, -2.5), (x0 + d, -2.5), width=0.8)
    c.arrow((right + 0.5, -1.5), (right + 1.9, -1.5))
    # the two tableaux
    tx = right + 3.0
    for name, rows, y0 in (("P", P, 0.6), ("Q", Q, -1.8)):
        c.label((tx - 0.6, y0 - 0.5), name, pos="center", size="small")
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                x, y = tx + j * 0.75, y0 - i * 0.75
                c.polygon([(x, y), (x + 0.75, y), (x + 0.75, y - 0.75), (x, y - 0.75)], width=0.6)
                c.label((x + 0.375, y - 0.375), str(v), pos="center", size="small")
