"""S24, Chapter 5, fig:fdx-opening (index.md).

A cross-section of a dish: the parabola y = x^2/4, which has the focus F = (0, 1). Rays that come straight down,
parallel to the axis, hit the dish and are reflected through F. For a point P = (t, t^2/4) the reflected ray is the
segment PF.
"""
import math

from mhb.figlib import WIDE, figure

F = (0.0, 1.0)
XS = (-2.6, -1.4, 0.8, 2.0)
for t in XS:
    P = (t, t * t / 4)
    assert abs(math.dist(P, F) - (P[1] + 1)) < 1e-12  # focus and directrix y = -1

ALT = ("A parabola that opens upward, the cross-section of a dish, from x = -3 to 3. Four vertical rays come down "
       "from above and hit the parabola at x = -2.6, -1.4, 0.8 and 2. From each point a reflected ray goes to the "
       "focus F at (0, 1), on the axis of the dish.")


@figure("s24-fdx-opening", size=(WIDE, 2.2), aspect="equal", alt=ALT)
def opening(c):
    c.function(lambda x: x * x / 4, -3.0, 3.0, width=2.0)
    c.segment((0, -0.2), (0, 3.4), color="muted", dash="dashed")
    for t in XS:
        P = (t, t * t / 4)
        c.arrow((t, 3.4), P, color="ink")
        c.arrow(P, F, color="ink")
    c.point(F, "F", pos="above right", color="accent")   # above the level ray into F
