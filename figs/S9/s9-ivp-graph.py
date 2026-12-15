"""S9, Chapter 11, fig:ivp-graph. The graph of time against the number of painters for the fence of 24
painter-hours: the points (1, 24), (2, 12), (3, 8), (4, 6), (6, 4), (8, 3), (12, 2), (24, 1) and the curve y = 24/x
through them."""

from mhb.figlib import FULL, figure
from s9kit_ivp import inverse_graph

WORK = 24
XS = [1, 2, 3, 4, 6, 8, 12, 24]


@figure("s9-ivp-graph", size=(FULL, 2.9), alt="Eight points on a curve that falls steeply at first and then flattens, from (1, 24) to (24, 1); it comes close to both axes but does not meet them.")
def graph(c):
    inverse_graph(c, WORK, XS, xmax=26, ymax=26, xstep=2, ystep=2, sx=0.33, sy=0.095,
                  xname="painters", yname="hours", labels=(0, 3, 7))
