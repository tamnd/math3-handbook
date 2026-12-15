"""S9, Chapter 4, fig:spd-graph-steady. Distance-time graphs of three steady speeds over 2 hours: walking at 4 km/h
(dotted), cycling at 12 km/h (the accent) and a scooter at 20 km/h (dashed). Each is a straight line through 0, and
the faster the speed, the steeper the line. The step from 1 h to 2 h on the cycling line is marked: 1 hour across,
12 km up."""

from mhb.figlib import FULL, figure
from s9kit_spd import frame

SPEEDS = [(4, "walk", "dotted", "ink"), (12, "bike", "solid", "accent"), (20, "scooter", "dashed", "ink")]
TMAX, DMAX = 2, 40
SX, SY = 2.4, 0.07


@figure("s9-spd-graph-steady", size=(FULL, 3.2), alt="Three straight lines from 0 on a grid of time in hours against distance in km: 4 km/h dotted, 12 km/h solid and 20 km/h dashed. A step of 1 hour and 12 km is marked under the solid line.")
def graph(c):
    P = frame(c, TMAX, DMAX, 0.5, 5, sx=SX, sy=SY, xname="time (h)", yname="distance (km)")
    for v, name, dash, col in SPEEDS:
        assert v * TMAX <= DMAX
        c.curve([P(0, 0), P(TMAX, v * TMAX)], color=col, dash=dash, width=1.1)
        c.text(P(TMAX, v * TMAX), f"{name}, {v} km/h", pos="right", size="footnotesize")
    c.path([P(1, 12), P(2, 12)], color="accent", width=0.6, dash="dashed")
    c.path([P(2, 12), P(2, 24)], color="accent", width=0.6, dash="dashed")
    c.label(P(1.5, 12), r"1\ \text{h}", pos="below", size="footnotesize", color="accent")
    c.label(P(2, 18), r"12\ \text{km}", pos="left", size="footnotesize", color="accent")
