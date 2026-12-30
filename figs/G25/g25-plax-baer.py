"""G25, Chapter 1, fig:plax-baer. A Baer subplane in the plane with 21 points of ex:plax-order-four.

The lines are M_i = {3, 6, 7, 12, 14} + i modulo 21. The program checks the plane, and it checks that each line contains
three multiples of 3 or one.
"""

import math

from mhb.figlib import FULL, figure

M = [frozenset((b + i) % 21 for b in (3, 6, 7, 12, 14)) for i in range(21)]
assert all(len(M[i] & M[j]) == 1 for i in range(21) for j in range(i))
assert all(sum(p in m and q in m for m in M) == 1 for p in range(21) for q in range(p))
BLACK = set(range(0, 21, 3))
assert [len(m & BLACK) for m in M] == [3 if i % 3 == 0 else 1 for i in range(21)]


def place(k):
    t = math.radians(90 - 360 * k / 21)
    return (math.cos(t), math.sin(t))


ALT = ("Twenty-one dots on a circle with the numbers 0 to 20. The seven multiples of 3 are black, the others white. A "
       "solid pentagon joins 3, 6, 7, 12 and 14, of which 3, 6 and 12 are black. A dashed pentagon joins 4, 7, 8, 13 "
       "and 15, of which only 15 is black.")


@figure("g25-plax-baer", size=(FULL * 0.65, 2.9), alt=ALT)
def plot(a):
    a.circle((0.0, 0.0), 1.0, color="light", width=0.6)
    a.polygon([place(k) for k in sorted(M[0])], color="accent", width=1.3)
    a.polygon([place(k) for k in sorted(M[1])], color="ink", width=0.9, dash="dashed")
    for k in range(21):
        a.point(place(k), str(k), pos=90 - 360 * k / 21, hollow=k not in BLACK, r=2.4, size="footnotesize")
    assert sorted(M[0] & BLACK) == [3, 6, 12] and sorted(M[1] & BLACK) == [15]
