"""D12, Chapter 12, fig:ckl-subset-sum. The numbers of the reduction to subset sum for two clauses.

The clauses are C1 = (x1 or not x2 or x3) and C2 = (not x1 or x2 or x3). The program builds the numbers as
ToSubsetSum in examples/D12/sat/reduce.go does (clause j in the digit 10^(j-1), variable i in the digit 10^(m+i-1)),
checks them against the values that TestSizes prints, 101 110 1010 1001 10011 10000 1 1 10 10 and the target 11133,
and checks by a search of all subsets that the subsets with the sum 11133 are exactly those that come from the
satisfying assignments and their slack numbers. It highlights the rows for x1 = x2 = 1, x3 = 0.
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure, style, tint

CLAUSES = [[(1, 1), (2, -1), (3, 1)], [(1, -1), (2, 1), (3, 1)]]
N, M = 3, 2
ROWS = []
for i in range(1, N + 1):
    for sign, name in ((1, f"y_{i}"), (-1, f"z_{i}")):
        val = 10 ** (M + i - 1) + sum(10 ** j for j, cl in enumerate(CLAUSES) if (i, sign) in cl)
        ROWS.append((name, val))
for j in range(1, M + 1):
    ROWS += [(f"g_{j}", 10 ** (j - 1)), (f"h_{j}", 10 ** (j - 1))]
TARGET = sum(10 ** (M + i) for i in range(N)) + sum(3 * 10 ** j for j in range(M))
assert [v for _, v in ROWS] == [101, 110, 1010, 1001, 10011, 10000, 1, 1, 10, 10] and TARGET == 11133

hits = {s for k in range(len(ROWS) + 1) for s in combinations(range(len(ROWS)), k)
        if sum(ROWS[i][1] for i in s) == TARGET}
sats = [x for x in product([0, 1], repeat=N) if all(any((x[v - 1] == 1) == (s > 0) for v, s in cl) for cl in CLAUSES)]
assert {tuple(sorted(i for i in range(2 * N) if (i % 2 == 0) == (x[i // 2] == 1))) for x in sats} == \
    {tuple(i for i in s if i < 2 * N) for s in hits}
CHOSEN = {"y_1", "y_2", "z_3", "g_1", "h_1", "g_2", "h_2"}
assert sum(v for n, v in ROWS if n in CHOSEN) == TARGET
COLS = [r"x_3", r"x_2", r"x_1", r"C_2", r"C_1"]

ALT = ("A table with the columns x3, x2, x1, C2, C1 and one row for each number: y1 = 00101, z1 = 00110, "
       "y2 = 01010, z2 = 01001, y3 = 10011, z3 = 10000, g1 = h1 = 00001, g2 = h2 = 00010, and the target 11133 "
       "below a line. The rows y1, y2, z3 and the four slack numbers are shaded in the accent colour; their "
       "digits sum to 1, 1, 1, 3, 3.")

CW, RH = 0.42, 0.24


@figure("d12-ckl-subset-sum", size=(FULL * 0.6, 3.0), alt=ALT)
def subset_sum(c):
    for k, col in enumerate(COLS):
        c.label(((k + 1.5) * CW, 0), col, pos="center", size="scriptsize", color="muted")
    rows = ROWS + [("t", TARGET)]
    for r, (name, val) in enumerate(rows):
        y = -(r + 1) * RH - (0.12 if name == "t" else 0)
        if name in CHOSEN:
            c.polygon([(0.05, y - RH / 2), (6.5 * CW, y - RH / 2), (6.5 * CW, y + RH / 2), (0.05, y + RH / 2)],
                      color=None, fill=tint("accent", 0.8))
        c.label((0.5 * CW, y), name, pos="center", size="scriptsize")
        for k, d in enumerate(f"{val:05d}"):
            c.label(((k + 1.5) * CW, y), d, pos="center", size="scriptsize",
                    color="accent" if name == "t" else "ink")
    y = -(len(ROWS) + 0.5) * RH - 0.06
    c.segment((0.05, y), (6.5 * CW, y), color="ink", width=style.CTRL)
    c.segment((4.0 * CW, 0.5 * RH), (4.0 * CW, y - RH - 0.1), color="muted", width=style.CTRL, dash="dotted")
