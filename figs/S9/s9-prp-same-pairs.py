"""S9, Chapter 9, fig:prp-same-pairs. The same pairs of the cyclist (hours, km) in two pictures: (a) a double number
line, (b) points on a grid."""

from mhb.figlib import FULL, figure
from _s9 import double_line, proportional_graph


@figure("s9-prp-same-pairs", size=(FULL, 2.2), panels=2, ratios=(1.1, 1), share=False, alt="Left: a double number line with hours 0, 1, 2 and 4 over km 0, 15, 30 and 60. Right: the points (1, 15), (2, 30) and (4, 60) on a line through the origin.")
def same_pairs(a, b):
    double_line(a, [0, 1, 2, 4], [0, 15, 30, 60], length=5.0, gap=1.4, names=("hours", "km"), size="small",
                link_all=True)
    a.caption = "a double number line"
    proportional_graph(b, [1, 2, 4], 15, xmax=4, ymax=60, xstep=1, ystep=15, sx=1.1, sy=0.045, xname="hours",
                       yname="km")
    b.caption = "a graph"
