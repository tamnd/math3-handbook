"""S2, Chapter 3, fig:head-count-up. 63 - 28 by counting up: from 28 a hop of 2 to 30, a hop of 30 to 60 and a hop of 3 to 63; a brace under the line shows that the hops make 35.

Method: open_hops() of s2head with the stops 28, 30, 60 and 63 in proportion, and brace() under the line from 28 to 63 with the sum of the hops; the code checks that the sum is 63 - 28.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2head import open_hops, place_of
from s2kit import check

STOPS = (28, 30, 60, 63)


ALT = ("An empty number line with marks at 28, 30, 60 and 63. Three hops go to the right: +2 from 28 to 30, a big "
       "hop +30 from 30 to 60, and +3 from 60 to 63. A brace under the line from 28 to 63 reads 2 + 30 + 3 = 35.")


@figure("s2-head-count-up", size=(FULL, 1.75), alt=ALT)
def countup(c):
    kid(c)
    hops = [b - a for a, b in zip(STOPS, STOPS[1:])]
    check("difference", sum(hops), 63 - 28)
    xs = place_of(STOPS, 11.0)
    open_hops(c, STOPS, xs)
    c.brace((xs[-1], -0.95), (xs[0], -0.95), label=f"{' + '.join(map(str, hops))} = {sum(hops)}", size="normalsize")
