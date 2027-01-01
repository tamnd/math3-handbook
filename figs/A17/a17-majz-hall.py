"""A17, Chapter 3, fig:majz-hall. Distinct representatives for four sets.

A_1 = {a, b}, A_2 = {a}, A_3 = {b, c, d} and A_4 = {c}. The indices 1 to 4 are at the top and the elements a to d at
the bottom, with a line from i to each element of A_i. The thick lines are the representatives (b, a, d, c). The
shaded band marks S = {1, 2} and N(S) = {a, b}. The method: the program checks that the representatives are distinct
and lie in their sets, that Hall's condition holds for all 15 nonempty sets S, and that S = {1, 2} is tight.
"""

import itertools

from mhb.figlib import FULL, figure, style

SETS = {1: "ab", 2: "a", 3: "bcd", 4: "c"}
REP = {1: "b", 2: "a", 3: "d", 4: "c"}
ELEMS = "abcd"
assert len(set(REP.values())) == 4 and all(REP[i] in SETS[i] for i in SETS)
for r in range(1, 5):
    for S in itertools.combinations(SETS, r):
        assert len(set("".join(SETS[i] for i in S))) >= len(S)
assert set(SETS[1] + SETS[2]) == {"a", "b"}

DX, TOP = 1.5, 2.0
TOPS = {i: ((i - 1) * DX, TOP) for i in SETS}
BOTS = {e: (k * DX, 0.0) for k, e in enumerate(ELEMS)}

ALT = ("Four dots in a top row, labeled 1 to 4, and four dots in a bottom row, labeled a to d. Lines join 1 to a and "
       "b, 2 to a, 3 to b, c and d, and 4 to c. The lines from 1 to b, 2 to a, 3 to d and 4 to c are thick. A light "
       "band labeled S = {1, 2} covers the left part, with the dots 1, 2, a and b.")


@figure("a17-majz-hall", size=(FULL, 1.9), alt=ALT)
def hall(cv):
    cv.region([(-0.45, -0.45), (DX + 0.45, -0.45), (DX + 0.45, TOP + 0.45), (-0.45, TOP + 0.45)], color="accent",
              k=0.88)
    for i, s in SETS.items():
        for e in s:
            thick = REP[i] == e
            cv.segment(TOPS[i], BOTS[e], color="accent" if thick else "muted",
                       width=style.CURVE * 1.6 if thick else style.VECTOR)
    for i, p in TOPS.items():
        cv.point(p, str(i), pos="above", r=2.0)
    for e, p in BOTS.items():
        cv.point(p, e, pos="below", r=2.0)
    cv.label((-0.45, TOP + 0.45), r"S = \{1, 2\}", pos="above right", size="footnotesize", color="accent")
