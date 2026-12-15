"""S13, Chapter 8, fig:frq-opening. A drawing pin lands point up or on its side, and Mai's 100 throws."""

from mhb.figlib import FULL, figure
from _s13 import table
from _s13p import pin

UP, SIDE = 62, 38


@figure("s13-frq-opening", size=(FULL, 1.5), alt="Left: a drawing pin lying flat on its head with the point up. Middle: a drawing pin on its side, resting on the edge of its head and on its point. Right: a table of Mai's 100 throws, 62 point up and 38 on its side.")
def opening(c):
    c.path([(0.0, 0.0), (3.0, 0.0)], color="ink", width=0.7)
    pin(c, (0.7, 0.0), up=True)
    pin(c, (2.15, 0.0), up=False)
    c.text((0.7, -0.08), "point up", pos="below", size="footnotesize")
    c.text((2.3, -0.08), "on its side", pos="below", size="footnotesize")
    assert UP + SIDE == 100
    table(c, [[r"\text{point up}", str(UP)], [r"\text{on its side}", str(SIDE)], [r"\text{throws}", str(UP + SIDE)]],
          at=(3.5, 0.75), cw=0.6, first=1.3, rh=0.3, size="footnotesize")
