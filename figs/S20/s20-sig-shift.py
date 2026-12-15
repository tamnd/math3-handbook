"""S20, Chapter 6, fig:sig-shift (02-sig-counting.md).

The terms 3, 5, 7, 9, 11 in a row of boxes. Above each box is k = 1..5, with 2k + 1 equal to the term; below it is
j = k - 1 = 0..4, with 2j + 3 equal to the same term.
"""
from mhb.figlib import FULL, figure

terms = [3, 5, 7, 9, 11]
for i, t in enumerate(terms):
    k, j = i + 1, i
    assert 2 * k + 1 == t == 2 * j + 3 and j == k - 1


@figure("s20-sig-shift", size=(FULL * 0.9, 1.9), alt="Five boxes with the numbers 3, 5, 7, 9 and 11. Above the boxes the index k runs from 1 to 5, with the rule 2k + 1. Below the boxes the index j runs from 0 to 4, with the rule 2j + 3. Each box has the same number in both numberings.")
def shift(c):
    for i, t in enumerate(terms):
        x = 1.3 * i
        c.region([(x - 0.4, -0.3), (x + 0.4, -0.3), (x + 0.4, 0.3), (x - 0.4, 0.3)], color="accent", k=0.8,
                 edge="ink", width=0.5)
        c.label((x, 0), str(t), pos="center")
        c.label((x, 0.95), f"k = {i + 1}", pos="center", size="small")
        c.arrow((x, 0.75), (x, 0.38), color="muted")
        c.label((x, -0.95), f"j = {i}", pos="center", size="small")
        c.arrow((x, -0.75), (x, -0.38), color="muted")
    c.label((5.9, 0.95), r"\text{term } 2k + 1", pos="right", size="small")
    c.label((5.9, -0.95), r"\text{term } 2j + 3", pos="right", size="small")
