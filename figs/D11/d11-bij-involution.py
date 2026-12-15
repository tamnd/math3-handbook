"""D11, Chapter 7, fig:bij-involution. The subsets of {1, 2, 3, 4} with at most two elements, paired by toggling 1.

A row for each size: the empty set, the four sets of size 1 and the six sets of size 2. A set of size k counts with the
sign (-1)^k. Toggling the element 1 pairs a set S with S xor {1}; the two sets of a pair have opposite signs. The
toggle stays in the family unless it makes a set of size 3, so the sets of size 2 without 1 have no partner. The
method: the program pairs the sets, checks that each pair has one set of each sign, that the sets with no partner are
the C(3, 2) = 3 sets of size 2 without 1, and that the signed sum 1 - 4 + 6 = 3 is (-1)^2 C(3, 2).
"""

import itertools
from math import comb

from mhb.figlib import FULL, figure, tint

N, MAXK = 4, 2
ROWS = [[frozenset(s) for s in itertools.combinations(range(1, N + 1), k)] for k in range(MAXK + 1)]
FAMILY = {s for row in ROWS for s in row}
PART = {s: s ^ {1} for s in FAMILY if (s ^ {1}) in FAMILY}
assert all(PART[PART[s]] == s and (len(s) - len(PART[s])) % 2 for s in PART)
ALONE = [s for s in FAMILY if s not in PART]
assert sorted(map(sorted, ALONE)) == [[2, 3], [2, 4], [3, 4]] and len(ALONE) == comb(N - 1, MAXK)
assert sum((-1) ** len(s) for s in FAMILY) == 1 - 4 + 6 == (-1) ** MAXK * comb(N - 1, MAXK)

ALT = ("Three rows of sets. Top: the empty set, with sign plus. Middle: {1}, {2}, {3}, {4}, with sign minus. Bottom: "
       "the six sets of size 2, with sign plus. Orange lines join each set to the set made by adding or removing 1: "
       "the empty set with {1}, {2} with {1,2}, {3} with {1,3}, {4} with {1,4}. The sets {2,3}, {2,4}, {3,4} have no "
       "partner and are shaded; they give the sum 3.")

DX, DY = 1.0, 0.85


def name(s):
    return r"\varnothing" if not s else r"\{" + ",".join(map(str, sorted(s))) + r"\}"


@figure("d11-bij-involution", size=(FULL, 2.0), alt=ALT)
def involution(c):
    place = {}
    for k, row in enumerate(ROWS):
        w = (len(row) - 1) * DX
        for i, s in enumerate(row):
            place[s] = (i * DX - w / 2, -k * DY)
    for s, t in PART.items():
        if len(s) < len(t):
            c.segment(place[s], place[t], color="accent", width=1.1)
    for s, p in place.items():
        c.rounded_rect(p[0] - 0.32, p[1] - 0.15, p[0] + 0.32, p[1] + 0.15, 0.06, color=tint("ink", 0.5), width=0.4,
                       fill=tint("accent", 0.7) if s in ALONE else "white")
        c.label(p, name(s), pos="center", size="scriptsize")
    for k in range(MAXK + 1):
        c.label((3.4, -k * DY), (r"+" if k % 2 == 0 else r"-") + r"\ \text{for size } " + str(k), pos="right",
                size="scriptsize")
    c.label((3.4, -2 * DY - 0.45), r"1 - 4 + 6 = 3 = \tbinom{3}{2}", pos="right", size="footnotesize")
