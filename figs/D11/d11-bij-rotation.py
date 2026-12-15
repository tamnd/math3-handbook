"""D11, Chapter 7, fig:bij-rotation. The 3-element subsets of {1, ..., 6} under a shift of their small part, p = 3.

Split a set A into B = A with {1, 2, 3} and C = A with {4, 5, 6}. The shift adds 1 to each element of B, with 3 + 1
read as 1, and keeps C. When B is neither empty nor all of {1, 2, 3}, the three shifts of A are different sets, and
their sums have the three different remainders modulo 3. The two sets {1, 2, 3} and {4, 5, 6} stay fixed. The method:
the program groups the 20 sets into orbits under the shift, checks that there are 6 orbits of 3 sets and 2 fixed sets,
that each orbit of 3 holds exactly one set with sum divisible by 3, and that the count 2 + 6 = 8 agrees with
(C(6, 3) - 2)/3 + 2.
"""

import itertools
from math import comb

from mhb.figlib import FULL, figure, tint

P = 3
SETS = [frozenset(a) for a in itertools.combinations(range(1, 2 * P + 1), P)]


def shift(a):
    return frozenset((x % P) + 1 if x <= P else x for x in a)


ORBITS, seen = [], set()
for a in SETS:
    if a in seen:
        continue
    orb = [a]
    while shift(orb[-1]) != a:
        orb.append(shift(orb[-1]))
    seen |= set(orb)
    ORBITS.append(orb)
BIG = [o for o in ORBITS if len(o) == P]
FIXED = [o[0] for o in ORBITS if len(o) == 1]
assert len(BIG) == 6 and sorted(map(sorted, FIXED)) == [[1, 2, 3], [4, 5, 6]]
assert all(sorted(sum(a) % P for a in o) == list(range(P)) for o in BIG)
assert all(sum(a) % P == 0 for a in FIXED)
GOOD = sum(1 for a in SETS if sum(a) % P == 0)
assert GOOD == 8 == (comb(2 * P, P) - 2) // P + 2

ALT = ("Six rows of three sets each, one row for each orbit of the shift, and a last row with the two fixed sets "
       "{1,2,3} and {4,5,6}. Under each set is its sum modulo 3. In each row of three, the remainders are 0, 1 and 2 "
       "in some order, and the set with remainder 0 is shaded. Both fixed sets are shaded too.")
DX, DY = 1.25, 0.42


def name(a):
    return r"\{" + ",".join(map(str, sorted(a))) + r"\}"


@figure("d11-bij-rotation", size=(FULL, 3.2), panels=1, alt=ALT)
def rotation(c):
    rows = BIG + [FIXED]
    for r, o in enumerate(rows):
        y = -r * DY
        for i, a in enumerate(o):
            x = i * DX
            good = sum(a) % P == 0
            c.rounded_rect(x - 0.42, y - 0.15, x + 0.42, y + 0.15, 0.06, color=tint("ink", 0.5), width=0.4,
                           fill=tint("accent", 0.7) if good else "white")
            c.label((x, y), name(a), pos="center", size="scriptsize")
            c.label((x + 0.47, y), r"\equiv " + str(sum(a) % P), pos="right", size="scriptsize")
    c.label((P * DX + 0.3, -2.5 * DY), r"\text{6 orbits of 3 sets: one good set each}", pos="right",
            size="footnotesize")
    c.label((P * DX + 0.3, -len(BIG) * DY), r"\text{2 fixed sets, both good}", pos="right", size="footnotesize")
    c.label((P * DX + 0.3, -4 * DY), r"(20 - 2)/3 + 2 = 8", pos="right", size="footnotesize")
