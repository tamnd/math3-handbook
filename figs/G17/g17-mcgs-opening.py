r"""G17, Chapter 10, fig:mcgs-opening.

The annulus 1 <= r <= 2 with r = 1 + t, three segments of constant angle, and their images under T(theta, t) = (theta + t, t).
"""

import math

from mhb.figlib import FULL, figure, tint

STARTS = [90, 210, 330]


def point(theta, t, cx=0.0):
    r = 1 + t
    return (cx + r * math.cos(2 * math.pi * theta), r * math.sin(2 * math.pi * theta))


def twist(theta, t):
    return (theta + t, t)


def walk(theta, cx, image, n=160):
    pts = []
    for i in range(n + 1):
        t = i / n
        pts.append(point(*(twist(theta, t) if image else (theta, t)), cx=cx))
    return pts


ALT = ("Two annuli, joined by an arrow with the letter T. The left one has three straight segments 1, 2, 3 from the inner to the "
       "outer circle. In the right one each segment has become a spiral with the same two ends, which runs once around "
       "counterclockwise from inside to outside. The middle circle is coloured in both.")


@figure("g17-mcgs-opening", size=(FULL, 2.45), alt=ALT)
def opening(c):
    c.view(-2.35, 7.35, -2.35, 2.35)
    for k, cx in enumerate((0.0, 5.0)):
        c.circle((cx, 0), 2, color=None, fill=tint("ink", 0.92))
        c.circle((cx, 0), 1, color=None, fill="white")
        c.circle((cx, 0), 2, color="ink", width=0.9)
        c.circle((cx, 0), 1, color="ink", width=0.9)
        c.circle((cx, 0), 1.5, color="accent", width=1.3)
        for j, deg in enumerate(STARTS):
            pts = walk(deg / 360, cx, k == 1)
            assert math.dist(pts[0], point(deg / 360, 0, cx)) < 1e-9 and math.dist(pts[-1], point(deg / 360, 1, cx)) < 1e-9
            c.path(pts, color="ink", width=1.1)
            c.point(pts[0], r=1.3)
            c.point(pts[-1], r=1.3)
            c.label((cx + 0.78 * math.cos(math.radians(deg)), 0.78 * math.sin(math.radians(deg))), str(j + 1), pos="center",
                    size="footnotesize")
            c.label((cx + 2.2 * math.cos(math.radians(deg)), 2.2 * math.sin(math.radians(deg))), str(j + 1), pos="center",
                    size="footnotesize")
    c.arrow((2.25, 0), (2.75, 0))
    c.label((2.5, 0), "T", pos="above")
