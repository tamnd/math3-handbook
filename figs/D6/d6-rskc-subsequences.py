"""D6, Chapter 6, fig:rskc-subsequences. Two increasing and two decreasing subsequences of 2 4 7 9 5 1 3 6 8.

The word w = 2 4 7 9 5 1 3 6 8 is drawn as the points (i, w_i). The left panel marks the disjoint increasing
subsequences 2 4 7 9 and 1 3 6 8, of total length 8. The right panel marks the disjoint strictly decreasing
subsequences 7 5 1 and 9 6, of total length 5. The insertion tableau P(w) = 1 3 5 6 8 | 2 4 9 | 7 is drawn on the right.
The program checks the subsequences, computes P(w) by row insertion, and finds by a search over all labelings that
a_2(w) = 8 = 5 + 3 and d_2(w) = 5 = 3 + 2, the sums of the first two rows and columns of the shape (5, 3, 1)
(thm:rskc-greene).
"""

from itertools import product

from mhb.figlib import FULL, figure

WORD = [2, 4, 7, 9, 5, 1, 3, 6, 8]
INC = [[2, 4, 7, 9], [1, 3, 6, 8]]
DEC = [[7, 5, 1], [9, 6]]


def insert(rows, x):
    rows = [list(r) for r in rows]
    for row in rows:
        c = next((k for k, v in enumerate(row) if v > x), None)
        if c is None:
            row.append(x)
            return rows
        row[c], x = x, row[c]
    rows.append([x])
    return rows


P = []
for letter in WORD:
    P = insert(P, letter)
assert P == [[1, 3, 5, 6, 8], [2, 4, 9], [7]]
SHAPE = [len(r) for r in P]
CONJ = [sum(1 for r in SHAPE if r > c) for c in range(SHAPE[0])]
assert SHAPE == [5, 3, 1] and CONJ == [3, 2, 2, 1, 1]


def positions(seq):
    """The places of the letters of seq in WORD; the letters of WORD are distinct."""
    return [WORD.index(v) for v in seq]


def best(k, ok):
    """The largest number of places covered by k chains, by a search over all labelings 0, 1, ..., k."""
    top = 0
    for lab in product(range(k + 1), repeat=len(WORD)):
        last, good = {}, True
        for q, l in enumerate(lab):
            if l == 0:
                continue
            if l in last and not ok(WORD[last[l]], WORD[q]):
                good = False
                break
            last[l] = q
        if good:
            top = max(top, sum(1 for l in lab if l))
    return top


for seq in INC:
    assert positions(seq) == sorted(positions(seq)) and seq == sorted(seq)
for seq in DEC:
    assert positions(seq) == sorted(positions(seq)) and all(a > b for a, b in zip(seq, seq[1:]))
assert not set(INC[0]) & set(INC[1]) and not set(DEC[0]) & set(DEC[1])
assert sum(map(len, INC)) == best(2, lambda a, b: a <= b) == SHAPE[0] + SHAPE[1] == 8
assert sum(map(len, DEC)) == best(2, lambda a, b: a > b) == CONJ[0] + CONJ[1] == 5
assert best(1, lambda a, b: a <= b) == 5 and best(1, lambda a, b: a > b) == 3

S = 0.3                   # distance of neighbouring places and values
GAP = 3.6                 # distance of the left edges of the panels
COLORS = ["series1", "series2"]

ALT = ("Two panels and a tableau. Each panel shows nine points: the point at place i and height w_i for the word "
       "2 4 7 9 5 1 3 6 8, each labeled by its letter. In the left panel, titled increasing, the points 2, 4, 7, 9 "
       "are joined by one polyline and the points 1, 3, 6, 8 by a second polyline in another color; the point 5 is "
       "hollow. In the right panel, titled decreasing, the points 7, 5, 1 are joined by one polyline and the points "
       "9, 6 by a second; the points 2, 4, 3, 8 are hollow. On the right is the tableau with the rows 1 3 5 6 8, "
       "2 4 9 and 7.")


@figure("d6-rskc-subsequences", size=(FULL, 2.3), alt=ALT)
def subsequences(c):
    for panel, (title, chains) in enumerate([("increasing", INC), ("decreasing", DEC)]):
        x0 = panel * GAP
        c.path([(x0, 0), (x0 + 10 * S, 0)], color="muted", width=0.4)
        c.path([(x0, 0), (x0, 10 * S)], color="muted", width=0.4)
        c.text((x0 + 5 * S, 10.6 * S), title, pos="center", size="small")
        used = {v for ch in chains for v in ch}
        for k, ch in enumerate(chains):
            pts = [(x0 + (WORD.index(v) + 1) * S, v * S) for v in ch]
            c.path(pts, color=COLORS[k], width=1.1)
        for i, v in enumerate(WORD, start=1):
            col = next((COLORS[k] for k, ch in enumerate(chains) if v in ch), "muted")
            c.point((x0 + i * S, v * S), color=col, hollow=v not in used)
            side = "right" if panel == 1 and v in (5, 6) else "above left"  # keep the labels off the lines
            c.label((x0 + i * S, v * S), str(v), pos=side, size="scriptsize", gap=1.6)
    B = 0.32
    tx, ty = 2 * GAP + 0.1, 7.4 * S
    c.label((tx + 2.5 * B, ty + 0.45 * B), "P(w)", pos="center", size="small")
    for i, row in enumerate(P):
        for j, v in enumerate(row):
            x, y = tx + j * B, ty - i * B
            c.polygon([(x, y), (x + B, y), (x + B, y - B), (x, y - B)], width=0.6)
            c.label((x + B / 2, y - B / 2), str(v), pos="center", size="small")
