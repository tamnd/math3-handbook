"""D14, Chapter 11, fig:pcpg-degree. A vertex of degree 5 becomes a cloud of 5 points (lem:pcpg-degree)."""

import math

from mhb.figlib import FULL, figure, tint

K = 5
DIR = [math.radians(90 + 360 * i / K) for i in range(K)]
PAIRS = [(i, j) for i in range(K) for j in range(i)]
assert len(PAIRS) == 10

ALT = ("Two pictures with an arrow from the left one to the right one. Left: one vertex v in the middle with five heavy lines that go out in five directions. "
       "Right: a light coloured disc with five points on a circle. One of the five heavy lines starts at each point and goes out. "
       "Thin coloured lines join the points inside the disc, one for each of the ten pairs. They stand for the expander of the cloud. "
       "Its degree is 32, so it has parallel lines and loops, and the picture leaves them out. At the right edge a short heavy line has the label old edge, old constraint, and a short thin line has the label edge of the expander, demands equal letters.")


def out(cx, cy, r, a):
    return cx + r * math.cos(a), cy + r * math.sin(a)


@figure("d14-pcpg-degree", size=(FULL, 1.9), alt=ALT)
def draw(c):
    a0, b0 = (2.3, 2.0), (8.0, 2.0)
    for a in DIR:
        c.segment(out(*a0, 0, a), out(*a0, 1.75, a), width=2.0)
        c.segment(out(*b0, 1.0, a), out(*b0, 1.95, a), width=2.0)
    c.circle(b0, 1.3, color=None, fill=tint("accent", 0.88), layer=0)
    for i, j in PAIRS:
        c.segment(out(*b0, 1.0, DIR[i]), out(*b0, 1.0, DIR[j]), width=0.7, color="accent")
    for a in DIR:
        c.point(out(*b0, 1.0, a), r=3.0)
    c.point(a0, r=3.4)
    c.label((a0[0] + 0.5, a0[1] - 0.16), "v", pos="center", size="small")
    c.arrow((4.6, 2.0), (5.6, 2.0), width=1.0)
    c.text((11.0, 2.6), "old edge, old constraint", pos="right", size="footnotesize")
    c.segment((10.9, 2.6), (10.4, 2.6), width=2.0)
    c.text((11.0, 1.9), "edge of the expander,", pos="right", size="footnotesize")
    c.text((11.0, 1.5), "demands equal letters", pos="right", size="footnotesize")
    c.segment((10.9, 1.9), (10.4, 1.9), width=0.7, color="accent")
    c.view(0.3, 14.6, 0.1, 4.1)
