"""S2, Chapter 3, fig:head-next-ten. Fill up the next ten: (a) 38 + 5 as a hop of 2 to 40 and a hop of 3 to 43; (b) 196 + 7 as a hop of 4 to 200 and a hop of 3 to 203.

Method: open_hops() of s2head on an open line, the stops in proportion to their values and both lines at one width; the code checks each hop and that the parts make 5 and 7.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2head import open_hops, place_of
from s2kit import check

W = 8.0
SUMS = ((38, 5, (38, 40, 43)), (196, 7, (196, 200, 203)))


ALT = ("Two empty number lines, side by side. (a) A hop +2 from 38 to 40, then a hop +3 from 40 to 43. (b) A hop +4 "
       "from 196 to 200, then a hop +3 from 200 to 203.")


@figure("s2-head-next-ten", size=(FULL, 1.15), panels=2, alt=ALT)
def nextten(a, b):
    for p, (n, k, stops) in zip((a, b), SUMS):
        kid(p)
        check(f"{n} + {k}", stops[-1], n + k)
        check("next ten", stops[1] % 10, 0)
        open_hops(p, stops, place_of(stops, W))
