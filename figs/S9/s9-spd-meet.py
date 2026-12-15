"""S9, Chapter 4, fig:spd-meet. Mai walks from home at 5 km/h. At the same time Leo cycles toward her from a village
12 km away at 15 km/h. On a graph of the distance from home, Mai's line goes up and Leo's line goes down. They
meet where the lines cross: after 36 minutes, 3 km from home."""

from fractions import Fraction as F

from mhb.figlib import FULL, figure
from s9kit_spd import frame

MAI, LEO, GAP = 5, 15, 12          # km/h, km/h, km
SX, SY = 0.075, 0.2


@figure("s9-spd-meet", size=(FULL, 3.0), alt="A graph of distance from home against time in minutes: Mai's line rises from 0, Leo's line falls from 12 km to 0 at 48 minutes, and they cross at 36 minutes and 3 km.")
def meet(c):
    P = frame(c, 60, 12, 10, 2, sx=SX, sy=SY, xname="time (minutes)", yname="distance from home (km)")
    t = F(GAP, MAI + LEO) * 60          # minutes until they meet
    d = F(MAI) * t / 60
    assert (t, d) == (36, 3)
    assert F(MAI) * t / 60 == GAP - F(LEO) * t / 60
    c.curve([P(0, 0), P(60, 5)], color="ink", width=1.1)
    c.text(P(60, 5), "Mai", pos="right", size="footnotesize")
    c.curve([P(0, GAP), P(F(GAP, LEO) * 60, 0)], color="accent", width=1.1)
    c.text(P(12, 9), "Leo", pos="above right", size="footnotesize")
    c.point(P(t, d), color="accent", r=2.6)
    c.path([P(t, 0), P(t, d)], color="muted", width=0.5, dash="dashed")
    c.label(P(t, d), r"(36,\,3)", pos="above right", size="footnotesize")
