"""N7, Chapter 1, fig:bsp-faber-schauder. The first seven hat functions of the Faber-Schauder system.

The hat of level j and place k (0 <= k < 2^j) is 0 outside [k/2^j, (k + 1)/2^j], 1 at the midpoint
(2k + 1)/2^(j + 1), and linear in between. The levels 0, 1 and 2 hold 1 + 2 + 4 = 7 hats. The program checks that
the hats of one level have disjoint open supports and that each hat is 0 at the dyadic points of lower levels.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def hat(j, k, x):
    a, b = Fr(k, 2 ** j), Fr(k + 1, 2 ** j)
    m = (a + b) / 2
    if x <= a or x >= b:
        return Fr(0)
    return (x - a) / (m - a) if x <= m else (b - x) / (b - m)


for j in range(3):
    for k in range(2 ** j):
        assert hat(j, k, Fr(2 * k + 1, 2 ** (j + 1))) == 1
        for i in range(2 ** j + 1):
            assert hat(j, k, Fr(i, 2 ** j)) == 0                    # 0 at the nodes of level j and below
        for k2 in range(2 ** j):
            if k2 != k:
                assert hat(j, k2, Fr(2 * k + 1, 2 ** (j + 1))) == 0
assert sum(2 ** j for j in range(3)) == 7

ALT = ("Three panels side by side, each over the interval from 0 to 1. The first shows one tent of height 1 with its "
       "peak at 1/2. The second shows two tents of height 1, on the two halves of the interval. The third shows four "
       "tents of height 1, on the four quarters.")


@figure("n7-bsp-faber-schauder", size=(FULL, 1.25), panels=3, alt=ALT)
def hats(*cs):
    for j, c in enumerate(cs):
        c.axes(0, 1.05, 0, 1.1, xlabel="", ylabel="", xticks=[0.5, 1], yticks=[1] if j == 0 else [],
               xticklabels=[r"\tfrac12", "1"], over=0.08)
        for k in range(2 ** j):
            a, b = k / 2 ** j, (k + 1) / 2 ** j
            c.path([(a, 0), ((a + b) / 2, 1), (b, 0)], color="accent", width=1.1)
        c.caption = f"level ${j}$"
