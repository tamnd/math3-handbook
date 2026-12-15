"""S9, Chapter 4, fig:spd-graph-stop. Leo's ride as a distance-time graph: 6 km in the first 30 minutes, a stop of
15 minutes, then 4 km in 20 minutes. The flat piece is the stop. The corners are computed from the legs."""

from mhb.figlib import FULL, figure
from s9kit_spd import frame, journey

LEGS = [(30, 6), (15, 0), (20, 4)]
SX, SY = 0.075, 0.27


@figure("s9-spd-graph-stop", size=(FULL, 3.2), alt="A graph of distance in km against time in minutes: a line up to 6 km at 30 minutes, a flat piece to 45 minutes, and a line up to 10 km at 65 minutes.")
def graph(c):
    P = frame(c, 70, 10, 10, 2, sx=SX, sy=SY, xname="time (minutes)", yname="distance from home (km)")
    pts = journey(c, P, LEGS)
    assert pts[-1] == (65, 10)
    c.text(P(37.5, 6), "stop", pos="above", size="footnotesize")
    c.text(P(15, 3), "12 km/h", pos="above left", size="footnotesize")
    c.text(P(55, 8), "12 km/h", pos="above left", size="footnotesize")
    speeds = [(dd * 60) / dt for dt, dd in LEGS]
    assert speeds == [12, 0, 12]
