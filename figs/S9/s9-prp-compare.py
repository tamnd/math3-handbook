"""S9, Chapter 9, fig:prp-compare. Two cars at steady speeds: car A passes (2, 160), so 80 km each hour; car B passes
(3, 180), so 60 km each hour. The steeper line is the faster car."""

from mhb.figlib import FULL, figure
from s9kit_prp import graph_at


@figure("s9-prp-compare", size=(FULL, 2.6), alt="Distance in km against time in hours, 0 to 4 hours. Car A is a line from the origin through (2, 160); car B is a less steep line through (3, 180).")
def compare(c):
    P = graph_at(c, (0, 0), 4, 320, 1, 40, 2.0, 0.0085, xname="time (h)", yname="distance (km)")
    for k, name, pt, col, dash in ((80, "car A", (2, 160), "accent", "solid"),
                                   (60, "car B", (3, 180), "ink", "dashed")):
        assert pt[1] == k * pt[0]
        c.curve([P(0, 0), P(4, 4 * k)], color=col, width=1.0, dash=dash)
        c.point(P(*pt), color=col, r=2.4)
        c.label(P(*pt), f"({pt[0]},\\,{pt[1]})", pos="above left" if k == 80 else "below right", size="footnotesize")
        c.text(P(4, 4 * k), name, pos="right", size="small")
