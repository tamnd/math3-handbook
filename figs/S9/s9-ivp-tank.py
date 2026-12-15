"""S9, Chapter 11, fig:ivp-tank. A non-example: a tank of 60 L loses 10 L each minute. The water left goes down as the
time goes up, but the points lie on a straight line that meets both axes, and time times water is not constant."""

from mhb.figlib import FULL, figure
from s9kit_ivp import grid_axes

START, RATE = 60, 10
TIMES = list(range(0, 7))


@figure("s9-ivp-tank", size=(FULL, 2.2), alt="Points of the water left in a tank, from 60 L at 0 minutes to 0 L at 6 minutes, on a straight line going down.")
def tank(c):
    pts = [(t, START - RATE * t) for t in TIMES]
    assert pts[-1][1] == 0
    products = {t * w for t, w in pts}
    assert len(products) > 1
    P = grid_axes(c, 7, 70, 1, 10, sx=0.75, sy=0.028, xname="time (min)", yname="water left (L)")
    c.curve([P(*pts[0]), P(*pts[-1])], color="accent")
    for p in pts:
        c.point(P(*p), color="accent", r=2.2)
