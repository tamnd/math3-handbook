"""S14, Chapter 10, fig:mdl-tank. The water in a tank, V = 600 - 25t, for t from 0 to 24 minutes, with the
dashed continuation of the line below the axis that does not belong to the story."""

from mhb.figlib import FULL, figure
from _s14 import dot, plane

BOX = (0, 30, -200, 700)


@figure("s14-mdl-tank", size=(FULL * 0.6, 2.8), alt="A coordinate plane with time in minutes across, from 0 to 30, and volume in litres up, from -200 to 700. A solid line segment falls from the point (0, 600) to the point (24, 0), with dots at both ends. A dashed line continues it below the time axis, to negative volumes.")
def tank(c):
    V = lambda t: 600 - 25 * t
    assert V(0) == 600 and V(24) == 0 and V(30) == -150 >= BOX[2]
    P = plane(c, *BOX, ux=0.1, uy=0.0035, xstep=2, ystep=100, xevery=3, yevery=2, names=("time (min)", "volume (L)"))
    c.path([P((24, 0)), P((30, V(30)))], color="accent", width=1.0, dash="dashed")
    c.path([P((0, 600)), P((24, 0))], color="accent", width=1.8)
    dot(c, P, (0, 600), label="(0, 600)", pos="right")
    dot(c, P, (24, 0), label="(24, 0)", pos="above right")
    c.label(P((12, V(12))), "V = 600 - 25t", pos="above right", size="small", color="ink", gap=4)
