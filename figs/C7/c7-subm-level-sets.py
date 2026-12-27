"""C7, Chapter 9, fig:subm-level-sets. The entries of a vector and the chain of sets that they give.

The vector is (0.5, 0.2, 0.9) and f is the cut function of a path with three vertices. The program sums the values of f at
the level sets with the lengths of the intervals and compares the sum with the formula of the order."""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, tint

UP = 3.0  # the scale of the vertical axis
W = {1: Fr(5, 10), 2: Fr(2, 10), 3: Fr(9, 10)}


def f(S):
    return ((1 in S) != (2 in S)) + ((2 in S) != (3 in S))


LEVELS = []
low = Fr(0)
for high in sorted(set(W.values())):
    LEVELS.append((low, high, tuple(e for e in W if W[e] >= high)))
    low = high
assert LEVELS == [(0, Fr(1, 5), (1, 2, 3)), (Fr(1, 5), Fr(1, 2), (1, 3)), (Fr(1, 2), Fr(9, 10), (3,))]
SUM = sum((b - a) * f(S) for a, b, S in LEVELS)
assert SUM == 1 == abs(W[1] - W[2]) + abs(W[2] - W[3])

ALT = ("Three vertical bars for the elements 1, 2, 3 with the heights 0.5, 0.2 and 0.9. Dashed horizontal lines at these heights cut the "
       "bars in layers. To the right of each layer stands its level set with its value: from 0.5 to 0.9 the set {3} with the value 1, from "
       "0.2 to 0.5 the set {1, 3} with the value 2, from 0 to 0.2 the set {1, 2, 3} with the value 0.")


@figure("c7-subm-level-sets", size=(FULL * 0.8, 1.95), alt=ALT)
def levels(c):
    c.view(-0.7, 6.6, -0.45, 2.85)
    for e, w in W.items():
        c.polygon([(e - 0.3, 0), (e + 0.3, 0), (e + 0.3, UP * float(w)), (e - 0.3, UP * float(w))], fill=tint("accent", 0.7), color="ink", width=0.9)
        c.label((e, 0), str(e), pos="below", size="footnotesize")
    c.segment((0.2, 0), (6.4, 0), color="ink", width=1.0)
    c.label((0.2, 0), "0", pos="left", size="scriptsize")
    for a, b, S in LEVELS:
        c.segment((0.2, UP * float(b)), (6.4, UP * float(b)), color="muted", width=0.8, dash="dashed")
        c.label((0.2, UP * float(b)), str(float(b)), pos="left", size="scriptsize")
        name = r"\{" + ",".join(map(str, S)) + r"\}"
        c.label((3.7, UP * float(a + b) / 2), name + r"\quad f = " + str(f(S)), pos="right", size="footnotesize")
