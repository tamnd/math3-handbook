"""D7, Chapter 5, fig:rmvl-tester. The probability that a sample of q vertices shows a triangle in the complete
tripartite graph with classes of 0.1 n, 0.45 n and 0.45 n vertices.

The program checks the value 0.1215 for q = 3, the first q with a probability above 2/3 for all triples (11) and for
separate groups of three (27), and compares both formulas for q = 3.
"""

import math

from mhb.figlib import figure, style

P = (0.1, 0.45, 0.45)
ONE = 6 * P[0] * P[1] * P[2]


def every(q):
    return 1 - sum((1 - p) ** q for p in P) + sum(p ** q for p in P)


def groups(q):
    return 1 - (1 - ONE) ** (q // 3)


assert math.isclose(ONE, 0.1215) and math.isclose(every(3), ONE)
assert min(q for q in range(3, 40) if every(q) > 2 / 3) == 11
assert min(q for q in range(3, 60, 3) if groups(q) > 2 / 3) == 27
assert all(every(q) > groups(q) for q in range(6, 33, 3))

ALT = ("A plot of probability against the number q of vertices from 3 to 30. Filled points rise fast from 0.12 at q "
       "= 3 and cross the dashed line at two thirds at q = 11. Open points at the multiples of 3 from 6 on rise "
       "slowly and cross the line at q = 27.")


@figure("d7-rmvl-tester", size=(4.5, 2.5), aspect="auto", alt=ALT)
def tester(c):
    c.axes(0, 31, 0, 1, xlabel="q", ylabel="", xticks=[3, 11, 27], yticks=[2 / 3, 1],
           xticklabels=["3", "11", "27"], yticklabels=[r"\frac{2}{3}", "1"], over=0.06)
    c.path([(0, 2 / 3), (31, 2 / 3)], color="muted", width=style.VECTOR, dash="dashed")
    for q, f in ((11, every), (27, groups)):
        c.path([(q, 0), (q, f(q))], color="light", width=style.CTRL, dash="dashed")
    for q in range(3, 31):
        c.point((q, every(q)), color="series1", r=1.9)
    for q in range(6, 31, 3):
        c.point((q, groups(q)), color="series2", hollow=True, r=2.2)
