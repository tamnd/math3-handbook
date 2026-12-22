"""S8, front matter, fig:s8-front-tools. The things for the book, from left to right: square tiles, counters,
matchsticks, a sheet of square paper, two dice, a coin and a spinner with four equal parts and a paper clip.

Method: plain drawing with the school kit; the spinner parts are four quarter turns, checked to add to a full turn.
"""
import math

from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import coin, counter, die, kid

from s8kit_front import FILL, LIGHT, check, matchstick


ALT = ("From left to right: 4 square tiles, 4 round counters, 3 matchsticks, a sheet of square paper, two dice "
       "showing 5 and 3, a coin marked 10, and a spinner of 4 equal parts with a pointer at the centre.")


@figure("s8-front-tools", size=(FULL, 1.55), alt=ALT)
def front_tools(c):
    kid(c)
    # square tiles: an L of 4 tiles
    s = 0.62
    for i, j in [(0, 0), (1, 0), (2, 0), (0, 1)]:
        c.rounded_rect(i * s, j * s, (i + 1) * s - 0.06, (j + 1) * s - 0.06, 0.05, color="ink", width=0.6,
                       fill=FILL if (i + j) % 2 == 0 else LIGHT)
    # counters
    for k, (x, y) in enumerate([(2.6, 0.3), (3.15, 0.3), (2.87, 0.8), (3.42, 0.8)]):
        counter(c, (x, y), 0.25, "full" if k % 2 == 0 else "ring")
    # matchsticks
    for k in range(3):
        x = 4.1 + 0.28 * k
        matchstick(c, (x, 0.0), (x + 0.12, 1.15))
    # square paper
    x0 = 5.4
    c.polygon([(x0, -0.05), (x0 + 1.6, -0.05), (x0 + 1.6, 1.25), (x0, 1.25)], color="ink", width=0.6, fill="white")
    for k in range(1, 8):
        c.segment((x0 + 0.2 * k, -0.05), (x0 + 0.2 * k, 1.25), color="light", width=0.4)
    for k in range(1, 7):
        c.segment((x0, -0.05 + 0.185 * k), (x0 + 1.6, -0.05 + 0.185 * k), color="light", width=0.4)
    # dice
    die(c, 5, at=(7.75, 0.85), size=0.72)
    die(c, 3, at=(8.25, 0.25), size=0.72)
    # coin
    coin(c, (9.55, 0.6), s=0.95, value="10")
    # spinner: four equal parts and a paper clip held by a pencil at the middle
    cx, cy, r = 11.3, 0.6, 0.72
    parts = 4
    check("a full turn", parts * (360 // parts), 360)
    for k in range(parts):
        a0, a1 = 90 - 90 * (k + 1), 90 - 90 * k
        pts = [(cx, cy)] + [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * t / 20)),
                             cy + r * math.sin(math.radians(a0 + (a1 - a0) * t / 20))) for t in range(21)]
        c.polygon(pts, color="ink", width=0.5, fill=tint("accent", 0.55) if k % 2 == 0 else "white")
    c.circle((cx, cy), r, color="ink", width=0.8)
    a = math.radians(35)
    tip = (cx + 0.62 * r * math.cos(a), cy + 0.62 * r * math.sin(a))
    back = (cx - 0.2 * r * math.cos(a), cy - 0.2 * r * math.sin(a))
    c.path([back, tip], color="ink", width=2.4)
    c.path([back, tip], color="white", width=1.0)
    c.circle((cx, cy), 0.07, color="ink", width=0.5, fill="ink")
