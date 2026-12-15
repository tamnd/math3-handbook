"""A3, Chapter 3, fig:hom-circle-quotient. The real line wound onto the circle R/Z.

The map x -> (cos 2 pi x, sin 2 pi x) sends x and x + n to the same point for every integer n. Its kernel is Z. Two
families of points, 0.25 + n and 0.6 + n for n = 0, 1, 2, are drawn on the line and joined to their common images on
the circle. The program checks that each family has one image.
"""

import math

from mhb.figlib import WIDE, figure


def wind(x, c=(1.6, 2.4), r=0.75):
    return (c[0] + r * math.cos(2 * math.pi * x), c[1] + r * math.sin(2 * math.pi * x))


FAMILIES = [(0.25, "series1"), (0.6, "series2")]
for a, _ in FAMILIES:
    imgs = {tuple(round(v, 9) for v in wind(a + n)) for n in range(3)}
    assert len(imgs) == 1

ALT = ("A number line from minus a half to three and a half with ticks at 0, 1, 2, 3, and a circle above it. Three "
       "blue points at 0.25, 1.25 and 2.25 on the line are joined by dashed lines to one blue point at the top of "
       "the circle. Three orange points at 0.6, 1.6 and 2.6 are joined to one orange point at the lower left of the "
       "circle.")


@figure("a3-hom-circle-quotient", size=(WIDE, 2.7), alt=ALT)
def circle(c):
    c.segment((-0.4, 0), (3.6, 0), color="ink", width=0.8, arrow="->")
    for k in range(4):
        c.tick((k, 0))
        c.label((k, 0), str(k), pos="below", size="footnotesize", gap=4)
    c.circle((1.6, 2.4), 0.75, color="ink", width=0.9)
    c.point(wind(0), color="ink", r=1.6)
    c.label(wind(0), "0", pos="right", size="scriptsize")
    for a, col in FAMILIES:
        q = wind(a)
        for n in range(3):
            c.segment((a + n, 0), q, color=col, width=0.6, dash="dashed")
            c.point((a + n, 0), color=col, r=2.2)
        c.point(q, color=col, r=2.6)
    c.label((3.6, 0), r"\mathbb{R}", pos="right", size="footnotesize")
    c.label(wind(0.125, r=0.8), r"\mathbb{R}/\mathbb{Z}", pos="above right", size="footnotesize")
