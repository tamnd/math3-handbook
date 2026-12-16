"""S24, Chapter 4, fig:con-opening (index.md).

The double cone seen from the side, cut by four planes seen edge-on. The cone has its axis upright and the half-angle
30 degrees, so its sides make the angle 60 degrees with the horizontal. Each plane passes through the point (0, 1) on
the axis and is tilted by 0, 40, 60 and 80 degrees. Tilted less than the sides: a closed curve (circle, ellipse);
parallel to a side: a parabola; steeper than the sides: a hyperbola that cuts both halves of the cone.
"""
import math

from mhb.figlib import WIDE, figure

ALPHA = math.radians(30)
K = math.tan(ALPHA)
TILTS = (0, 40, 60, 80)
assert abs(math.degrees(math.atan(1 / K)) - 60) < 1e-9

ALT = ("Four panels, each the side view of a double cone: two lines crossing at the apex at the origin, making an X "
       "that opens up and down, with the dashed upright axis. A thick line, the cutting plane seen edge-on, passes "
       "through the point 1 above the apex. Panel a: the line is horizontal (a circle). Panel b: it is tilted by 40 "
       "degrees and crosses both sides of the upper half (an ellipse). Panel c: it is tilted by 60 degrees, parallel to "
       "the right side of the cone (a parabola). Panel d: it is tilted by 80 degrees and crosses the upper and the "
       "lower half (a hyperbola).")

H = 2.2
W = 1.5


def plane(t):
    """The ends of the plane through (0, 1) with the tilt t, cut to the box |x| <= W, |z| <= H."""
    lo, hi = -W / math.cos(t), W / math.cos(t)
    if math.sin(t) > 1e-9:
        lo, hi = max(lo, (-H - 1) / math.sin(t)), min(hi, (H - 1) / math.sin(t))
    return (lo * math.cos(t), 1 + lo * math.sin(t)), (hi * math.cos(t), 1 + hi * math.sin(t))


assert plane(0) == ((-W, 1), (W, 1))


@figure("s24-con-opening", size=(WIDE, 2.2), panels=4, aspect="equal", alt=ALT)
def opening(*cs):
    names = ("circle", "ellipse", "parabola", "hyperbola")
    for c, th, name in zip(cs, TILTS, names):
        t = math.radians(th)
        c.segment((-H * K, -H), (H * K, H), color="ink")
        c.segment((H * K, -H), (-H * K, H), color="ink")
        c.segment((0, -H), (0, H), color="muted", dash="dashed")
        p, q = plane(t)
        c.segment(p, q, color="accent", width=1.8)
        c.point((0, 0), color="ink")
        c.caption = name
