"""N8, Chapter 10, fig:pont-groups. The groups R, Z, T and Z/8Z with a neighbourhood of 0.

In R it is (-1/2, 1/2). On the circle of radius 1 it is the arc of the angles with |theta| < 1/2. In Z and Z/8Z the
same condition leaves only the point 0, which is an open set.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
assert [n for n in range(-3, 4) if abs(n) < 0.5] == [0]
assert [j for j in range(8) if min(j, 8 - j) < 0.5] == [0]

ALT = ("Left: a line on which the point 0 and the interval from -1/2 to 1/2 around it are highlighted, and below it "
       "separate dots at the integers from -3 to 3 with the dot at 0 highlighted. Right: a circle on which a short "
       "arc around the point 0 is highlighted, and eight points of a circle with the point 0 highlighted.")


def on(c, a, r=1.0):
    return (c[0] + r * math.cos(a), c[1] + r * math.sin(a))


@figure("n8-pont-groups", size=(FULL * 0.95, 1.7), aspect="equal", alt=ALT)
def groups(c):
    top, bottom = 0.75, -0.75
    c.segment((-3.4, top), (3.4, top), width=0.9)
    c.segment((-0.5, top), (0.5, top), color="accent", width=2.6)
    c.point((0, top), color="accent")
    c.label((0, top), "0", pos="below", size="footnotesize")
    for x in (-0.5, 0.5):
        c.tick((x, top), direction=(1, 0), color="accent")
    c.label((-3.4, top), r"\mathbb{R}", pos="left")
    for n in range(-3, 4):
        c.point((n, bottom), color="accent" if n == 0 else "ink", r=2.4 if n == 0 else 1.7)
        c.label((n, bottom), str(n), pos="below", size="footnotesize", gap=4)
    c.label((-3.4, bottom), r"\mathbb{Z}", pos="left")
    m = (5.6, 0)
    c.circle(m, 1, width=0.9)
    deg = math.degrees(0.5)
    c.arc(m, 1, -deg, deg, color="accent", width=2.6)
    c.point(on(m, 0), color="accent")
    c.label(on(m, 0), "0", pos="right", size="footnotesize")
    c.label(m, r"\mathbb{T}", pos="center")
    m = (8.8, 0)
    for j in range(8):
        a = 2 * PI * j / 8
        c.point(on(m, a), color="accent" if j == 0 else "ink", r=2.4 if j == 0 else 1.7)
        c.label(on(m, a, 1.0), str(j), pos=45 * j, size="footnotesize", gap=3.5)
    c.label(m, r"\mathbb{Z}/8\mathbb{Z}", pos="center")
