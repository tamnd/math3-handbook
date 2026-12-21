"""D4, Chapter 8, fig:corr-counterexample. A measure that is not log-supermodular, and two increasing events with
negative correlation.

The ground set is the set of the three edges 1, 2, 3 of a triangle, and mu is uniform on the three graphs with two
edges: mu(12) = mu(13) = mu(23) = 1/3 and mu(S) = 0 for the other sets S. This is the uniform random graph on three
vertices with two edges. Panel (a) gives the weights on the cube; panel (b) draws the three graphs, with the missing
edge dashed. The method: the program checks that the weights sum to 1, that the pair S = 12, T = 13 breaks the
condition, mu(12) mu(13) = 1/9 > 0 = mu(123) mu(1), and that the increasing events A = {1 in S} and B = {2 in S}
have mu(A) = mu(B) = 2/3 and mu(A & B) = 1/3 < 4/9.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure, style

POS = {(): (0, 0), (1,): (-1, 1), (2,): (0, 1), (3,): (1, 1), (1, 2): (-1, 2), (1, 3): (0, 2), (2, 3): (1, 2),
       (1, 2, 3): (0, 3)}
SETS = [frozenset(s) for s in POS]
AT = {frozenset(s): p for s, p in POS.items()}
EDGES = [(s, t) for s in SETS for t in SETS if s < t and len(t) == len(s) + 1]
MU = {s: Fraction(1, 3) if len(s) == 2 else Fraction(0) for s in SETS}
assert sum(MU.values()) == 1
s12, s13 = frozenset([1, 2]), frozenset([1, 3])
assert MU[s12] * MU[s13] == Fraction(1, 9) > 0 == MU[s12 | s13] * MU[s12 & s13]
PA = sum(MU[s] for s in SETS if 1 in s)
PB = sum(MU[s] for s in SETS if 2 in s)
PAB = sum(MU[s] for s in SETS if {1, 2} <= s)
assert PA == PB == Fraction(2, 3) and PAB == Fraction(1, 3) < PA * PB == Fraction(4, 9)


def name(s):
    return r"\emptyset" if not s else "".join(str(i) for i in sorted(s))


# the triangle: edge 1 joins u and v, edge 2 joins v and w, edge 3 joins w and u
CORNER = [(0, 0), (1, 0), (0.5, math.sqrt(3) / 2)]
SIDE = {1: (0, 1), 2: (1, 2), 3: (2, 0)}

ALT = ("(a) The diagram of the eight subsets of {1, 2, 3}; the three sets 12, 13 and 23 have the weight 1/3 and "
       "the other five have the weight 0. (b) Three triangles; each has two solid sides and one dashed side, and "
       "each side is dashed in one of them.")


@figure("d4-corr-counterexample", size=(FULL, 2.2), panels=2, share=False, ratios=(1, 1.3), alt=ALT)
def counterexample(a, b):
    for s, t in EDGES:
        a.segment(AT[s], AT[t], color="light", width=style.CTRL)
    for s in SETS:
        live = MU[s] > 0
        a.point(AT[s], name(s), pos="left", color="ink" if live else "muted", hollow=not live, r=2.4,
                size="footnotesize")
        a.label(AT[s], r"\tfrac{1}{3}" if live else "0", pos="right", color="ink" if live else "muted",
                size="footnotesize")
    a.caption = "the weights"
    for k, s in enumerate(sorted((s for s in SETS if len(s) == 2), key=sorted)):
        dx = 1.6 * k
        for e, (i, j) in SIDE.items():
            p, q = CORNER[i], CORNER[j]
            here = e in s
            b.segment((p[0] + dx, p[1]), (q[0] + dx, q[1]), color="ink" if here else "muted",
                      width=style.VECTOR if here else style.CTRL, dash="solid" if here else "dashed")
            mid = ((p[0] + q[0]) / 2 + dx, (p[1] + q[1]) / 2)
            b.label(mid, str(e), pos="below" if e == 1 else ("right" if e == 2 else "left"), size="scriptsize",
                    color="ink" if here else "muted")
        for x, y in CORNER:
            b.point((x + dx, y), r=1.8)
        b.label((0.5 + dx, -0.45), name(s), pos="center", size="footnotesize")
    b.caption = "the three graphs"
