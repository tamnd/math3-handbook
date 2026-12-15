"""S10, Chapter 5, fig:imu-opening. The water in a tank falls by 4 cm each hour, and now it is at the mark 0. In 3
hours it will be at 3 x (-4) = -12; 3 hours ago it was at (-3) x (-4) = 12."""

from mhb.figlib import figure
from s10kit_bz import vline, vmove

U = 0.105
RATE, HOURS = -4, 3


@figure("s10-imu-opening", size=(3.0, 3.4), alt="A vertical scale from -14 to 14 centimetres. A dot at 12 is marked 3 hours ago, a dot at 0 is marked now, and a dot at -12 is marked in 3 hours. A dashed arrow goes down from 0 to -12, and a solid arrow goes up from 0 to 12.")
def opening(c):
    Y = vline(c, -14, 14, unit=U, x=0, step=2, every=2, side="left")
    later, before = HOURS * RATE, (-HOURS) * RATE
    assert later == -12 and before == 12
    for v, name in [(before, "3 hours ago"), (0, "now"), (later, "in 3 hours")]:
        c.point((0, Y(v)), color="accent", r=2.4)
        c.text((0.75, Y(v)), name, pos="right", size="footnotesize")
    vmove(c, Y, 0, 0, later, bulge=0.4)
    vmove(c, Y, 0, 0, before, bulge=0.4)
