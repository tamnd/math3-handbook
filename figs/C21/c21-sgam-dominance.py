"""C21, Chapter 1, fig:sgam-dominance. A never-best response that only a mixed strategy dominates.

The rows T, M and B give 3q, 1 and 3 - 3q against the belief that puts the probability q on L. The program checks on
a grid of q that the upper envelope max(3q, 3 - 3q) lies strictly above the line of M, that neither T nor B by itself
dominates M (T is below M at q = 0, and B at q = 1), and that the mixture 1/2 T + 1/2 B gives 3/2 > 1 for every q.
"""

from fractions import Fraction as F

from mhb.figlib import figure

T = lambda q: 3 * q
M = lambda q: 1
B = lambda q: 3 - 3 * q
MIX = lambda q: (T(q) + B(q)) / 2
for k in range(101):
    q = F(k, 100)
    assert max(T(q), B(q)) > M(q)
    assert MIX(q) == F(3, 2) > M(q)
assert T(0) < M(0) and B(1) < M(1)

ALT = ("A graph over q from 0 to 1. A rising line T goes from 0 to 3, a falling line B goes from 3 to 0, and a "
       "horizontal line M lies at height 1. The two slanted lines cross at height 3/2, and a dashed horizontal line "
       "at height 3/2 is labeled with the mixture of T and B. The line M lies below the dashed line everywhere.")


@figure("c21-sgam-dominance", size=(3.7, 2.3), aspect="auto", alt=ALT)
def dominance(p):
    p.axes(0, 1, 0, 3, xlabel="q", ylabel="", xticks=(0, 0.5, 1), yticks=(1, 1.5, 3),
           xticklabels=("0", r"\tfrac12", "1"), yticklabels=("1", r"\tfrac32", "3"), over=0.08)
    p.segment((0, 0), (1, 3), color="ink", width=1.0)
    p.segment((0, 3), (1, 0), color="ink", width=1.0)
    p.segment((0, 1), (1, 1), color="accent", width=1.2)
    p.segment((0, 1.5), (1, 1.5), color="ink", width=0.8, dash="dashed")
    p.label((1, 3), "T", pos="right", gap=3)
    p.label((0, 3), "B", pos="right", gap=4)
    p.label((1, 1), "M", pos="right", color="accent", gap=3)
    p.label((1, 1.5), r"\tfrac12 T + \tfrac12 B", pos="right", gap=3)
