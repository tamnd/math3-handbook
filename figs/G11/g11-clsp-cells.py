"""G11, Chapter 1, fig:clsp-cells. The six Schubert cells of Gr_2(R^4) and their reduced echelon patterns.

A symbol sigma = (s1, s2) with 1 <= s1 < s2 <= 4 gives a 2 x 4 pattern: row i has 1 in the column sigma_i, a star in each column
l < sigma_i that is not in sigma, and 0 elsewhere. The program checks that the number of stars is n(sigma) = (s1 - 1) + (s2 - 2), that
the dimensions are 0, 1, 2, 2, 3, 4, and that six pairs tau <= sigma (entry by entry) have dimensions that differ by 1.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

N, K = 4, 2
SYM = [(1, 2), (1, 3), (2, 3), (1, 4), (2, 4), (3, 4)]
assert sorted(SYM, key=lambda s: (s[1], s[0])) == SYM and set(SYM) == set(combinations(range(1, N + 1), K))


def pattern(s):
    rows = []
    for i in range(K):
        rows.append(["1" if l == s[i] else ("*" if l < s[i] and l not in s else "0") for l in range(1, N + 1)])
    return rows


def dim(s):
    return sum(s[i] - (i + 1) for i in range(K))


for s in SYM:
    assert sum(r.count("*") for r in pattern(s)) == dim(s)
assert [dim(s) for s in SYM] == [0, 1, 2, 2, 3, 4]
EDGES = [(t, s) for t in SYM for s in SYM if all(a <= b for a, b in zip(t, s)) and dim(s) == dim(t) + 1]
assert len(EDGES) == 6

DX, CW, RH = 2.35, 0.42, 0.40     # the step between cells, and the width of a column and the height of a row of a pattern
POS = {s: (DX * j, {(2, 3): 0.85, (1, 4): -0.85}.get(s, 0.0)) for j, s in enumerate(SYM)}
HALF = 2 * CW + 0.12              # half the width of the frame of a pattern

ALT = ("Six small 2 by 4 patterns in a row, for the symbols (1,2), (1,3), (2,3), (1,4), (2,4) and (3,4). Each pattern has a 1 in "
       "each row, stars for the free entries and zeros elsewhere. The symbol is above each pattern and the dimension, from 0 to 4, "
       "is below it. The third pattern is a little higher and the fourth a little lower. Lines join the patterns (1,2) and (1,3), "
       "(1,3) and (2,3), (1,3) and (1,4), (2,3) and (2,4), (1,4) and (2,4), and (2,4) and (3,4).")


@figure("g11-clsp-cells", size=(FULL, 2.1), alt=ALT)
def cells(a):
    for t, s in EDGES:
        (x0, y0), (x1, y1) = POS[t], POS[s]
        a.segment((x0 + HALF, y0), (x1 - HALF, y1), color="muted", width=0.8)
    for s in SYM:
        x, y = POS[s]
        a.rounded_rect(x - HALF, y - RH - 0.08, x + HALF, y + RH + 0.08, 0.12, color="series1", width=0.7)
        for i, row in enumerate(pattern(s)):
            for l, e in enumerate(row):
                p = (x + CW * (l - 1.5), y + RH * (0.5 - i))
                txt = r"\ast" if e == "*" else e
                a.label(p, txt, pos="center", color="series2" if e == "*" else ("ink" if e == "1" else "muted"),
                        size="footnotesize")
        a.label((x, y + RH + 0.08), f"({s[0]}, {s[1]})", pos="above", gap=3)
        a.label((x, y - RH - 0.08), str(dim(s)), pos="below", gap=3, color="series1")
