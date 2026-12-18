"""N6, Chapter 13, fig:haus-cantor-covers. The stages of the Cantor set and a set U that meets one interval.

The rows are the stages C_0, ..., C_4 of the Cantor middle-thirds set: C_k is the union of 2^k closed intervals of
length 3^(-k). Each row has a label with the number of intervals and the sum 2^k (3^(-k))^s, which is 1 for s = log
2/log 3. The shaded strip is a set U = [0.62, 0.69], of diameter 0.07, so 3^(-3) <= diam U < 3^(-2). Such a set
meets at most one interval of C_2, because two intervals of C_2 are at least 1/9 apart, and here it meets [6/9, 7/9]
only (prop:haus-cantor).

The program builds the stages, checks the counts, the sums, the gaps between intervals of C_2 (at least 1/9), and
that U meets exactly one interval of C_2 and lies between the two bounds on its diameter.
"""

import math

from mhb.figlib import FULL, figure

S = math.log(2) / math.log(3)
STAGES = [[(0.0, 1.0)]]
for _ in range(4):
    STAGES.append([p for a, b in STAGES[-1] for p in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))])
for k, row in enumerate(STAGES):
    assert len(row) == 2 ** k and all(abs(b - a - 3.0 ** -k) < 1e-12 for a, b in row)
    assert abs(sum((b - a) ** S for a, b in row) - 1) < 1e-12
GAPS = [STAGES[2][i + 1][0] - STAGES[2][i][1] for i in range(3)]
assert min(GAPS) >= 1 / 9 - 1e-12
U = (0.62, 0.69)
assert 3.0 ** -3 <= U[1] - U[0] < 3.0 ** -2
MEETS = [(a, b) for a, b in STAGES[2] if a <= U[1] and U[0] <= b]
assert len(MEETS) == 1 and abs(MEETS[0][0] - 6 / 9) < 1e-12

ALT = ("Five rows of intervals, the stages 0 to 4 of the Cantor set, each row with a label giving its number of "
       "intervals. A thin shaded vertical strip crosses all rows near 0.65; in the third row it meets just one "
       "interval.")


@figure("n6-haus-cantor-covers", size=(FULL, 1.8), aspect="auto", alt=ALT)
def cantor_covers(c):
    c.region([(U[0], -0.35), (U[1], -0.35), (U[1], 4.35), (U[0], 4.35)], color="accent", edge="accent")
    c.label((sum(U) / 2, 4.35), "U", pos="above", size="small")
    for k, row in enumerate(STAGES):
        y = 4 - k
        for a, b in row:
            c.segment((a, y), (b, y), color="ink", width=2.2)
        text = r"C_0 = [0, 1]" if k == 0 else rf"C_{k}:\ {2 ** k}\ \text{{intervals of length }}3^{{-{k}}}"
        c.label((1.04, y), text, pos="right", size="footnotesize")
    c.view(-0.02, 1.62, -0.5, 4.8)
