"""D14, Chapter 1, fig:tihi-zone-times. The rounds in which each zone may change, for 64 rounds.

The program counts the dots of each row and checks the bound s (1 + log s) for the sum of the block sizes.
"""

import math

from mhb.figlib import FULL, figure

S = 64
ROWS = [[t for t in range(1, S + 1) if t % 2**i == 0] for i in range(7)]
assert [len(r) for r in ROWS] == [64, 32, 16, 8, 4, 2, 1]
assert all(len(r) * 2**i == S for i, r in enumerate(ROWS))   # the same work in each row
LAST = [max(i for i in range(7) if t in ROWS[i]) for t in range(1, S + 1)]   # the last zone that round t visits
assert sum(2**i for i in LAST) <= S * (1 + math.log2(S)) and math.isclose(S * (1 + math.log2(S)), 448)

ALT = ("Seven rows of dots over the rounds from 1 to 64, with the zone numbers 0 to 6 at the left, 0 at the bottom. "
       "The lowest row has a small dot at each round. Each higher row has half as many dots, twice as far apart, and "
       "the area of a dot is twice as large. Row 6 has only one large dot, at round 64.")


@figure("d14-tihi-zone-times", size=(FULL, 2.3), aspect="auto", alt=ALT)
def zone_times(c):
    c.axes(0, S + 2, -0.8, 6.4, xlabel="", ylabel="", xticks=[1, 8, 16, 24, 32, 40, 48, 56, 64], yticks=range(7),
           origin=(0, -0.8), zero="", over=0.6)
    for i, row in enumerate(ROWS):
        c.segment((0.4, i), (S + 1.4, i), color="light", width=0.4)
        for t in row:
            c.point((t, i), color="accent", r=0.75 * 2**(i / 2))   # the area is proportional to the block
    c.text((S / 2, -2.2), "round", size="footnotesize")
    c.text((0, 7.1), "zone", pos="above", size="footnotesize")
