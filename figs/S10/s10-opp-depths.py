"""S10, Chapter 2, fig:opp-depths. Two divers under a boat: Mai at -12 m and Leo at -20 m. Leo is deeper: his
height has the larger absolute value, so it is the smaller number."""

from mhb.figlib import HALF, figure, tint
from s10kit_bz import vline

U = 0.09
DIVERS = [(-12, "Mai"), (-20, "Leo")]


@figure("s10-opp-depths", size=(HALF + 0.6, 2.8), alt="A vertical scale from 5 to -25 metres with the surface of the sea at 0, a boat at 0, Mai at -12 m and Leo at -20 m.")
def depths(c):
    c.polygon([(0, 0), (2.6, 0), (2.6, -26 * U), (0, -26 * U)], fill=tint("accent", 0.92), color=None)
    Y = vline(c, -25, 5, unit=U, step=5, side="left", shade=False, over=0.15)
    c.path([(0, 0), (2.6, 0)], color="ink", width=0.9)
    c.polygon([(0.9, 0.0), (1.7, 0.0), (1.85, 0.22), (0.75, 0.22)], fill="white", color="ink", width=0.7)
    c.text((1.95, 0.12), "boat", pos="right", size="footnotesize")
    for h, name in DIVERS:
        c.point((1.3, Y(h)), color="accent", r=2.4)
        c.path([(0.1, Y(h)), (1.2, Y(h))], color="muted", width=0.4, dash="dotted")
        c.text((1.45, Y(h)), f"{name}, ${h}$ m", pos="right", size="footnotesize")
