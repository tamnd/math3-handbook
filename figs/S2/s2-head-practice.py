"""S2, Chapter 3, fig:head-practice. Two open number lines for the exercises: (a) from 34, a hop of 20 to the box A and a hop of 5 to the box B; (b) from 72, a hop back of 30 to the box C and a hop back of 4 to the box D.

Method: open_hops() of s2head with the stops in proportion; the stops to find are drawn as letters in dashed boxes. The code works out the hidden values (54, 59, 42, 38) for the solutions.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2head import open_hops, place_of
from s2kit import check

PARTS = (((34, 54, 59), ["34", "A", "B"]), ((72, 42, 38), ["72", "C", "D"]))


ALT = ("Two empty number lines, side by side. (a) From 34, a hop +20 to a dashed box A, then a hop +5 to a dashed "
       "box B. (b) From 72, a hop −30 to the left to a dashed box C, then a hop −4 to a dashed box D.")


@figure("s2-head-practice", size=(FULL, 1.35), panels=2, alt=ALT)
def practice(a, b):
    check("hidden", [s for st, _ in PARTS for s in st[1:]], [54, 59, 42, 38])
    for p, (stops, names) in zip((a, b), PARTS):
        kid(p)
        open_hops(p, stops, place_of(stops, 7.0), names=names, boxes={1, 2})
