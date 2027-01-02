"""D6, Chapter 6, fig:rskc-bumping. Two bumping paths, for x <= y and for x > y (lem:rskc-row-bumping).

The tableau T has the rows 1 1 3 3 5 | 2 4 4 6 | 5 6. Left: x = 2, then y = 3. Right: x = 3, then y = 2. The program
inserts the letters by rows, keeps the two bumping paths, and checks the statements of the bumping lemma: for x <= y
the second path lies strictly right of the first in each row that both reach, and its new cell c' is strictly right of
and weakly above the new cell c of the first; for x > y the second path lies weakly left of the first in each row that
the first reaches, and c' is strictly below and weakly left of c. It also checks that both results are semistandard
and that the paths move weakly left from row to row.
"""

from mhb.figlib import FULL, figure, tint

T = [[1, 1, 3, 3, 5], [2, 4, 4, 6], [5, 6]]


def insert(rows, x):
    rows = [list(r) for r in rows]
    path = []
    for r in range(len(rows) + 1):
        if r == len(rows):
            rows.append([x])
            path.append((r, 0))
            return rows, path
        row = rows[r]
        c = next((k for k, v in enumerate(row) if v > x), len(row))
        path.append((r, c))
        if c == len(row):
            row.append(x)
            return rows, path
        row[c], x = x, row[c]
    raise AssertionError("unreachable")


def semistandard(rows):
    shape_ok = all(len(rows[i]) >= len(rows[i + 1]) for i in range(len(rows) - 1))
    rows_ok = all(r[j] <= r[j + 1] for r in rows for j in range(len(r) - 1))
    cols_ok = all(rows[i][j] < rows[i + 1][j] for i in range(len(rows) - 1) for j in range(len(rows[i + 1])))
    return shape_ok and rows_ok and cols_ok


CASES = []
for x, y in ((2, 3), (3, 2)):
    t1, p1 = insert(T, x)
    t2, p2 = insert(t1, y)
    assert semistandard(t1) and semistandard(t2)
    for p in (p1, p2):
        assert all(p[k + 1][1] <= p[k][1] for k in range(len(p) - 1))
    (r, c), (r2, c2) = p1[-1], p2[-1]
    common = range(min(len(p1), len(p2)))
    if x <= y:
        assert all(p2[k][1] > p1[k][1] for k in common)
        assert c2 > c and r2 <= r
    else:
        assert len(p2) > len(p1) and all(p2[k][1] <= p1[k][1] for k in common)
        assert r2 > r and c2 <= c
    CASES.append((x, y, t2, p1, p2))
assert CASES[0][2] == [[1, 1, 2, 3, 3], [2, 3, 4, 5], [4, 6, 6], [5]]
assert CASES[1][2] == [[1, 1, 2, 3, 3], [2, 3, 4, 5], [4, 6, 6], [5]]

B = 0.3
SHIFT = 5 * B + 1.2
FIRST = tint("accent", 0.6)
SECOND = tint("muted", 0.8)

ALT = ("Two copies of the same final tableau, with rows 1 1 2 3 3, 2 3 4 5, 4 6 6 and 5. Left, titled x = 2, "
       "y = 3: the path of x is shaded dark in the cells (1,3), (2,2), (3,1) and the new cell (4,1), labeled c; the "
       "path of y is shaded light in the cells (1,5), (2,4) and the new cell (3,3), labeled c prime. Right, titled "
       "x = 3, y = 2: the path of x is shaded dark in the cells (1,5), (2,4) and the new cell (3,3), labeled c; the "
       "path of y is shaded light in the cells (1,3), (2,2), (3,1) and the new cell (4,1), labeled c prime.")


@figure("d6-rskc-bumping", size=(FULL, 1.9), alt=ALT)
def bumping(c):
    for k, (x, y, t2, p1, p2) in enumerate(CASES):
        x0 = k * SHIFT
        c.label((x0 + 2.5 * B, 0.45 * B), f"x = {x}, \\ y = {y}", pos="center", size="small")
        for i, row in enumerate(t2):
            for j, v in enumerate(row):
                xx, yy = x0 + j * B, -i * B
                fill = FIRST if (i, j) in p1 else SECOND if (i, j) in p2 else None
                c.polygon([(xx, yy), (xx + B, yy), (xx + B, yy - B), (xx, yy - B)], width=0.6, fill=fill)
                c.label((xx + B / 2, yy - B / 2), str(v), pos="center", size="small")
        for (i, j), name in ((p1[-1], "c"), (p2[-1], "c'")):
            assert j == len(t2[i]) - 1     # the new cell ends its row, so the label to its right is free
            c.label((x0 + (j + 1) * B + 0.3 * B, -i * B - B / 2), name, pos="center", size="small")
