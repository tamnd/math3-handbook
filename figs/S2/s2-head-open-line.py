"""S2, Chapter 3, fig:head-open-line. 46 + 27 on an open number line: a hop of 20 to 66, a hop of 4 to the next ten, 70, and a hop of 3 to 73.

Method: open_hops() of s2head with the stops 46, 66, 70 and 73 in proportion to their values; the code checks that the hops make 27.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2head import open_hops, place_of
from s2kit import check

STOPS = (46, 66, 70, 73)


ALT = ("An empty number line with marks at 46, 66, 70 and 73. Three hops go to the right: a big hop +20 from 46 to "
       "66, a hop +4 from 66 to 70, and a hop +3 from 70 to 73.")


@figure("s2-head-open-line", size=(FULL, 1.2), alt=ALT)
def openline(c):
    kid(c)
    check("hops", STOPS[-1] - STOPS[0], 27)
    open_hops(c, STOPS, place_of(STOPS, 11.0))
