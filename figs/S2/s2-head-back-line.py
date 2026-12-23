"""S2, Chapter 3, fig:head-back-line. 63 - 28 with hops back: 20 to 43, 3 to the ten 40, and 5 to 35.

Method: open_hops() of s2head with the stops 63, 43, 40 and 35, placed in proportion so that the hops go to the left; the code checks that the hops take away 28.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2head import open_hops, place_of
from s2kit import check

STOPS = (63, 43, 40, 35)


ALT = ("An empty number line with marks at 35, 40, 43 and 63. Three hops go to the left: a big hop −20 from 63 to "
       "43, a small hop −3 from 43 to 40, and a hop −5 from 40 to 35.")


@figure("s2-head-back-line", size=(FULL, 1.2), alt=ALT)
def back(c):
    kid(c)
    check("hops", STOPS[0] - STOPS[-1], 28)
    open_hops(c, STOPS, place_of(STOPS, 11.0))
