"""F1, Chapter 9, fig:clock-mod-7. The integers modulo 7 on a clock, and the powers of 3 walking round it.

The hour k stands for the class of k modulo 7. The arrows join 3^0, 3^1, 3^2, ... in turn: 1, 3, 2, 6, 4, 5 and back to
1, so 3^6 is 1 modulo 7. The hour 0 is not on the walk. The method: the program computes the powers with pow(3, k, 7)
and checks that the walk visits each nonzero hour once before it returns to 1.
"""

import math

from mhb.figlib import figure

R = 1.0
WALK = [pow(3, k, 7) for k in range(7)]
assert WALK == [1, 3, 2, 6, 4, 5, 1] and sorted(WALK[:6]) == [1, 2, 3, 4, 5, 6]


def at(k, r=R):
    t = math.radians(90 - 360 * k / 7)
    return (r * math.cos(t), r * math.sin(t))


def inner(i, d):
    """The place for the name 3^i: at distance d from its hour, on the bisector of the arrows in and out."""
    p, a, b = at(WALK[i], 0.94), at(WALK[(i - 1) % 6], 0.94), at(WALK[i + 1], 0.94)
    u = [0.0, 0.0]
    for q in (a, b):
        n = math.hypot(q[0] - p[0], q[1] - p[1])
        u = [u[0] + (q[0] - p[0]) / n, u[1] + (q[1] - p[1]) / n]
    n = math.hypot(*u)                              # n = 2 cos(h), h = half the angle between the arrows
    d = max(d, 0.085 / math.sqrt(1 - (n / 2) ** 2))  # keep the name clear of both arrows in a narrow angle
    return (p[0] + d * u[0] / n, p[1] + d * u[1] / n)


ALT = ("A circle with the hours 0 to 6, 0 at the top. Coloured arrows inside the circle go from 1 to 3, 3 to 2, 2 to "
       "6, 6 to 4, 4 to 5 and 5 back to 1: the powers of 3 modulo 7.")


@figure("f1-clock-mod-7", size=(2.4, 2.4), alt=ALT)
def clock(c):
    c.circle((0, 0), R, color="ink", width=0.6)
    for k in range(7):
        c.point(at(k), color="muted" if k == 0 else "ink", r=1.6)
        c.label(at(k, 1.17), str(k), pos="center", size="footnotesize", color="muted" if k == 0 else "ink")
    for i in range(6):
        p, q = at(WALK[i], 0.94), at(WALK[i + 1], 0.94)
        c.arrow(p, q, color="accent", width=0.7)
    for i in range(6):
        c.label(inner(i, 0.3), f"3^{{{i}}}", pos="center", color="accent", size="scriptsize")
