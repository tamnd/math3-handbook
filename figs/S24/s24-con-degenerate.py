"""S24, Chapter 4, fig:con-degenerate (01-con-slices.md).

Planes through the apex of the double cone, seen from the side. A flat plane meets the cone only at the apex (a point),
a plane along a side touches the cone along one line, and a steep plane cuts it in two crossing lines.
"""
import math

from mhb.figlib import WIDE, figure

K = math.tan(math.radians(30))
H = 2.0
assert abs(math.degrees(math.atan2(1, K)) - 60) < 1e-9

ALT = ("Three panels, each the side view of a double cone as an X through the apex at the origin. Panel a: a "
       "horizontal thick line through the apex, which meets the cone only there. Panel b: a thick line through the "
       "apex along the right side of the cone. Panel c: a steep thick line through the apex, tilted by 80 degrees, "
       "which cuts the cone in two lines through the apex.")


@figure("s24-con-degenerate", size=(WIDE, 1.9), panels=3, aspect="equal", alt=ALT)
def degenerate(a, b, c):
    for cv, deg, name in ((a, 0, "a point"), (b, 60, "one line"), (c, 80, "two lines")):
        cv.segment((-H * K, -H), (H * K, H), color="ink")
        cv.segment((H * K, -H), (-H * K, H), color="ink")
        cv.segment((0, -H), (0, H), color="muted", dash="dashed")
        t = math.radians(deg)
        L = min(1.5 / math.cos(t), H / max(math.sin(t), 1e-9))
        cv.segment((-L * math.cos(t), -L * math.sin(t)), (L * math.cos(t), L * math.sin(t)), color="accent",
                   width=1.8)
        cv.point((0, 0), color="accent", r=2.4)
        cv.caption = name
