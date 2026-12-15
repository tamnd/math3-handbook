"""S10, Chapter 1, fig:bz-opening. Mai's thermometer in the morning at 4 degrees below zero and at noon at 2 degrees
above zero, on the same scale from -10 to 10."""

from mhb.figlib import HALF, figure
from _s10 import thermometer

MORNING, NOON = -4, 2


@figure("s10-bz-opening", size=(HALF + 0.9, 2.4), panels=2, share=True, alt="Two thermometers with a scale from -10 to 10. The first shows 4 degrees below zero, the second 2 degrees above zero.")
def opening(a, b):
    for c, t, name in ((a, MORNING, "in the morning"), (b, NOON, "at noon")):
        thermometer(c, -10, 10, t, unit=0.17, step=5, mark=(t,))
        c.caption = name
