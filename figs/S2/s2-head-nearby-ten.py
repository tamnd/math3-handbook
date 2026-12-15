"""S2, Chapter 3, fig:head-nearby-ten. Use a nearby ten: (a) 37 + 9 as a hop of 10 to 47 and a hop back of 1 to 46; (b) 52 - 19 as a hop back of 20 to 32 and a hop forwards of 1 to 33.

Method: open_hops() of s2head; the hop of 1 goes under the line, and on an open line the places need not be to scale, so the two near stops are set a little apart by hand. The code checks that each way gives 37 + 9 and 52 - 19.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2head import open_hops
from s2kit import check

PARTS = (((37, 47, 46), (0.0, 4.6, 3.6), 37 + 9), ((52, 32, 33), (4.6, 0.0, 1.0), 52 - 19))


@figure("s2-head-nearby-ten", size=(FULL, 1.45), panels=2)
def nearby(a, b):
    for p, (stops, xs, want) in zip((a, b), PARTS):
        kid(p)
        check("end", stops[-1], want)
        open_hops(p, stops, xs, below=[False, True], heights=[0.9, 0.45])
