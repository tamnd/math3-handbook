"""S2, Chapter 3, fig:head-two-ways. Two ways for 58 + 36: (a) Lan hops 30, 2 and 4 (58, 88, 90, 94); (b) Kim hops 2, 30 and 4 (58, 60, 90, 94).

Method: open_hops() of s2head twice on one canvas, one line over the other, with the stops placed by place_of() (in proportion, but no hop shorter than a set gap); the code checks that both ways end at 94.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2head import open_hops, place_of
from s2kit import check

WAYS = (("(a) Lan", (58, 88, 90, 94), 2.2), ("(b) Kim", (58, 60, 90, 94), 0.0))


ALT = ("Two empty number lines from 58 to 94, one over the other. (a) Lan: a big hop +30 from 58 to 88, then +2 to "
       "90, then +4 to 94. (b) Kim: a hop +2 from 58 to 60, then a big hop +30 to 90, then +4 to 94.")


@figure("s2-head-two-ways", size=(FULL, 1.9), alt=ALT)
def twoways(c):
    kid(c)
    for who, stops, y in WAYS:
        check(who, stops[-1], 58 + 36)
        xs = [2.4 + x for x in place_of(stops, 10.0)]
        open_hops(c, stops, xs, y=y)
        c.label((0.0, y), who, pos="right", size="normalsize", gap=0, math=False)
