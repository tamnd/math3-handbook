"""D15, Chapter 4, fig:fing-isolation. The threshold of the edge u1 v1 in ex:fing-isolation-k33.

With the weights w of the example, the program computes the least weight lambda_0 = 18 of a perfect matching of
K_{3,3} without u1 v1 and the least weight lambda_1 = 7 of the rest of a matching with it, so the threshold is 11. It
draws the least weight lambda_1 + t of a matching with the edge and the constant lambda_0, as t runs from 1 to 18.
"""

from itertools import permutations

from mhb.figlib import FULL, figure, style

W = [[3, 7, 12], [5, 1, 9], [11, 4, 6]]
PM = list(permutations(range(3)))
weight = {s: sum(W[i][s[i]] for i in range(3)) for s in PM}
assert sorted(weight.values()) == [10, 16, 18, 21, 24, 27]
L0 = min(weight[s] for s in PM if s[0] != 0)
L1 = min(weight[s] - W[0][0] for s in PM if s[0] == 0)
assert (L0, L1, L0 - L1) == (18, 7, 11)

ALT = ("A plot with the weight w of the edge u1 v1 from 1 to 18 on the horizontal axis and the least weight on the "
       "vertical axis. A rising line from 8 to 25 shows the least weight 7 + w of a matching with the edge. A dashed "
       "flat line at height 18 shows the least weight of a matching without it. The lines cross at w = 11, which is circled. A dot on the rising line at w = 3, height "
       "10, marks the actual weight.")


@figure("d15-fing-isolation", size=(FULL, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 19, 0, 27, xlabel="w", ylabel=r"\text{least weight}", xticks=[1, 3, 6, 11, 15, 18],
           yticks=[10, 18, 25], over=0.8, zero="0")
    c.point((L0 - L1, L0), color="ink", hollow=True, r=4.5)
    c.segment((1, L1 + 1), (18, L1 + 18), color="series1", width=style.CURVE)
    c.segment((1, L0), (18, L0), color="series2", width=style.CURVE, dash="dashed")
    c.label((18, L1 + 18), "7 + w", pos="right", size="scriptsize", color="series1")
    c.label((18, L0), "18", pos="right", size="scriptsize", color="series2")
    c.point((3, L1 + 3), color="ink", r=2.0)
    c.label((3, L1 + 3), r"w = 3", pos="above left", size="scriptsize", gap=3)
