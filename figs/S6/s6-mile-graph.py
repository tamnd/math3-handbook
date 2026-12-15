"""S6, milestone check, fig:s6-mile-graph. A line graph for question 15: the temperature in a town from 6 o'clock to 18 o'clock,
measured every 2 hours: 12, 15, 19, 23, 25, 24 and 20 degrees Celsius. The grid has a line at every 5 degrees.

Method: the points come from the two lists; axes, grid lines and the broken line are drawn with segment() and path();
the asserts check that the lists have the same length and that the largest rise is from 8 o'clock to 10 o'clock and from 10 o'clock to
12 o'clock (4 degrees each).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

HOURS = [6, 8, 10, 12, 14, 16, 18]
TEMPS = [12, 15, 19, 23, 25, 24, 20]
assert len(HOURS) == len(TEMPS)
RISES = [b - a for a, b in zip(TEMPS, TEMPS[1:])]
assert max(RISES) == 4 and RISES.index(4) == 1
SX, SY = 0.32, 0.07


def P(h, t):
    return ((h - 6) * SX, t * SY)


@figure("s6-mile-graph", size=(WIDE, 2.6), alt="A line graph of the temperature from 6 to 18 o'clock. It rises from 12 degrees to 25 degrees at 14 o'clock and then falls to 20 degrees.")
def graph(c):
    kid(c)
    for t in range(0, 31, 5):
        c.segment(P(6, t), P(18, t), color="muted", width=0.3)
        c.label(P(6, t), str(t), pos="left", size="small", gap=1.5)
    for h in HOURS:
        c.segment(P(h, 0), P(h, 30), color="muted", width=0.3)
        c.label(P(h, 0), str(h), pos="below", size="small", gap=1.5)
    c.segment(P(6, 0), P(18.6, 0), color="ink", width=0.8)
    c.segment(P(6, 0), P(6, 31.5), color="ink", width=0.8)
    c.path([P(h, t) for h, t in zip(HOURS, TEMPS)], color="accent", width=1.4)
    for h, t in zip(HOURS, TEMPS):
        c.circle(P(h, t), 0.05, color="accent", fill="accent")
    c.text((P(12, 0)[0], -0.3), "time (o'clock)", pos="below", size="small")
    c.text((P(6, 31.5)[0] + 0.1, P(6, 31.5)[1]), "temperature (°C)", pos="right", size="small")
