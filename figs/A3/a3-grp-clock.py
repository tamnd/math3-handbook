"""A3, Chapter 1, fig:grp-clock. The group Z/12 as a clock: 7 + 8 = 3.

The twelve classes 0 to 11 sit on a circle like the hours of a clock, 0 at the top and the numbers going clockwise.
Adding 8 moves eight steps clockwise. The arc starts at 7 and ends at 3, since 7 + 8 = 15 = 12 + 3. The program
checks the sum mod 12 and draws the arc through eight steps.
"""

import math

from mhb.figlib import figure

N, A, B = 12, 7, 8
assert (A + B) % N == 3


def at(k, r=1.0):
    t = math.radians(90 - 360 * k / N)
    return (r * math.cos(t), r * math.sin(t))


ALT = ("A circle with twelve dots labelled 0 to 11 clockwise like a clock face, 0 at the top. A curved arrow outside "
       "the circle runs clockwise from 7 through 8, 9, 10, 11 and 0 to 3, marked plus 8. The dots 7 and 3 are "
       "coloured.")


@figure("a3-grp-clock", size=(2.4, 2.4), alt=ALT)
def clock(c):
    c.circle((0, 0), 1.0, color="muted", width=0.6)
    for k in range(N):
        col = "series1" if k in (A, (A + B) % N) else "ink"
        c.point(at(k), color=col, r=2.0 if col != "ink" else 1.6)
        c.label(at(k, 0.8), str(k), pos="center", size="footnotesize", color=col)
    t0, t1 = 90 - 360 * A / N, 90 - 360 * (A + B) / N
    pts = [(1.2 * math.cos(math.radians(t)), 1.2 * math.sin(math.radians(t)))
           for t in [t0 + (t1 - t0) * i / 80 for i in range(81)]]
    c.path(pts, color="series1", width=0.9, arrow="->")
    c.label(at(11, 1.42), "+8", pos="center", size="footnotesize", color="series1")
