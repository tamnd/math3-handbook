"""N16, Chapter 1, fig:mps-preimage. The doubling map and the preimage of J = [0.3, 0.7).

The program computes the preimage with fractions and asserts that it consists of [0.15, 0.35) and [0.65, 0.85), each
of half the length of J.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

J = (Fr(3, 10), Fr(7, 10))
PRE = [((J[0] + e) / 2, (J[1] + e) / 2) for e in (0, 1)]
assert PRE == [(Fr(3, 20), Fr(7, 20)), (Fr(13, 20), Fr(17, 20))]
assert all(2 * (b - a) == J[1] - J[0] for a, b in PRE)
assert all(2 * x % 1 == y for p in PRE for x, y in zip(p, J))

ALT = ("The graph of the doubling map on the unit square, two parallel lines of slope 2. A shaded horizontal band at "
       "the heights 0.3 to 0.7 meets each line, and two vertical bands lead down to the two intervals of the preimage.")


@figure("n16-mps-preimage", size=(FULL * 0.8, 2.6), aspect="auto", alt=ALT)
def preimage(c):
    a, b = (float(x) for x in J)
    c.region([(0, a), (1, a), (1, b), (0, b)], color="light", k=0.4)
    for p in PRE:
        u, v = (float(x) for x in p)
        c.region([(u, 0), (v, 0), (v, b), (u, a)], color="accent", k=0.72)
    c.axes(0, 1, 0, 1, xlabel="x", ylabel="Tx", xticks=[0.15, 0.35, 0.65, 0.85, 1],
           xticklabels=["0.15", "0.35", "0.65", "0.85", "1"], yticks=[0.3, 0.7, 1], yticklabels=["0.3", "0.7", "1"],
           over=0.07)
    c.segment((0, 0), (0.5, 1), color="ink", width=1.2)
    c.segment((0.5, 0), (1, 1), color="ink", width=1.2)
    c.point((0.5, 1), hollow=True)
    c.point((1, 1), hollow=True)
    c.point((0.5, 0))
    for p in PRE:
        c.segment((float(p[0]), 0), (float(p[1]), 0), color="accent", width=2.6)
    c.segment((0, a), (0, b), color="accent", width=2.6)
    c.label((0, 0.5), "J", pos="right", color="accent", gap=5)
