"""D4, Chapter 1, fig:fmm-set-pairs. The random order in the proof of Bollobas's theorem.

The family has a = 2 and b = 1 on the ground set {1, 2, 3}: A_i = {1, 2, 3} minus {i} and B_i = {i}, so that A_i
and B_i are disjoint and A_i meets B_j for i != j. There are C(3, 2) = 3 pairs, the most the theorem allows. Each of
the 6 orders of {1, 2, 3} is a row; the event E_i, that every element of A_i comes before every element of B_i, holds
for exactly one i, which the row colors. The program checks the conditions on the family and that each order makes
exactly one event hold, so the probabilities 1/C(3, 2) add up to 1.
"""

from itertools import permutations

from mhb.figlib import FULL, figure

G = (1, 2, 3)
A = {i: set(G) - {i} for i in G}
B = {i: {i} for i in G}
for i in G:
    assert not (A[i] & B[i])
    for j in G:
        assert i == j or A[i] & B[j]
ROWS = []
for order in permutations(G):
    pos = {x: t for t, x in enumerate(order)}
    hold = [i for i in G if max(pos[x] for x in A[i]) < min(pos[x] for x in B[i])]
    assert len(hold) == 1
    ROWS.append((order, hold[0]))

ALT = ("Six boxes in two rows of three, one for each order of 1, 2 and 3. In each box the three numbers stand in "
       "that order; the first two form the set A_i and are drawn in one color, the last is B_i in another color, and "
       "the box is labeled E_i with i the last number. Each box has exactly one event.")


@figure("d4-fmm-set-pairs", size=(FULL, 1.4), panels=1, share=False, aspect="auto", alt=ALT)
def set_pairs(a):
    for r, (order, i) in enumerate(ROWS):
        x0 = (r % 3) * 6.0
        y = 1.6 - (r // 3) * 1.6
        a.rounded_rect(x0 - 0.5, y - 0.45, x0 + 2.5, y + 0.75, 0.25, color="light", width=0.6)
        for t, x in enumerate(order):
            col = "series2" if x in B[i] else "series1"
            a.point((x0 + t, y), str(x), pos="above", color=col, r=2.6)
        a.label((x0 + 2.9, y), f"E_{i}", pos="right", size="footnotesize")
