"""D6, Chapter 6, fig:rskc-pairs. The six permutations of 1, 2, 3 and their pairs (P(w), Q(w)).

The program computes P(w) by row insertion and Q(w) by recording the new cells, for each w in S_3. It checks that the
two tableaux of each pair are standard and have the same shape, that the six pairs are different, and that they are
all pairs of standard tableaux of the same shape with three cells: 1 + 2 * 2 + 1 = 6. It also checks that the
involutions 123, 132, 213 and 321 are the w with P(w) = Q(w).
"""

from itertools import permutations

from mhb.figlib import FULL, figure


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


def rs(w):
    p, q = [], []
    for k, x in enumerate(w, start=1):
        p, r = insert(p, x)
        if r == len(q):
            q.append([])
        q[r].append(k)
    return p, q


def standard(t, n):
    entries = sorted(v for row in t for v in row)
    rows_ok = all(r[j] < r[j + 1] for r in t for j in range(len(r) - 1))
    cols_ok = all(t[i][j] < t[i + 1][j] for i in range(len(t) - 1) for j in range(len(t[i + 1])))
    return entries == list(range(1, n + 1)) and rows_ok and cols_ok


PAIRS = [(w, *rs(w)) for w in permutations((1, 2, 3))]
for w, p, q in PAIRS:
    assert standard(p, 3) and standard(q, 3) and [len(r) for r in p] == [len(r) for r in q]
assert len({(str(p), str(q)) for _, p, q in PAIRS}) == 6
assert [w for w, p, q in PAIRS if p == q] == [(1, 2, 3), (1, 3, 2), (2, 1, 3), (3, 2, 1)]

B = 0.27               # side of a cell
ITEM = 9.2 * B         # width of one permutation with its pair
ROW = 5.6 * B          # height of one row of the figure

ALT = ("Six groups in two rows of three. Each group has a permutation of 1, 2, 3 on top and two tableaux below, "
       "labeled P and Q. 123: P and Q are the row 1 2 3. 132: P and Q are 1 2 over 3. 213: P and Q are 1 3 over 2. "
       "231: P is 1 3 over 2 and Q is 1 2 over 3. 312: P is 1 2 over 3 and Q is 1 3 over 2. 321: P and Q are the "
       "column 1, 2, 3.")


def tableau(c, x0, y0, t):
    for i, row in enumerate(t):
        for j, v in enumerate(row):
            x, y = x0 + j * B, y0 - i * B
            c.polygon([(x, y), (x + B, y), (x + B, y - B), (x, y - B)], width=0.6)
            c.label((x + B / 2, y - B / 2), str(v), pos="center", size="small")


@figure("d6-rskc-pairs", size=(FULL, 2.2), alt=ALT)
def pairs(c):
    for k, (w, p, q) in enumerate(PAIRS):
        x0, y0 = (k % 3) * ITEM, -(k // 3) * ROW
        c.label((x0 + 3.7 * B, y0 + 0.45 * B), r"w = " + "".join(map(str, w)), pos="center", size="small")
        tableau(c, x0, y0 - 0.3 * B, p)
        tableau(c, x0 + 4.4 * B, y0 - 0.3 * B, q)
        c.label((x0 - 0.5 * B, y0 - 0.8 * B), "P", pos="center", size="small")
        c.label((x0 + 3.85 * B, y0 - 0.8 * B), "Q", pos="center", size="small")
