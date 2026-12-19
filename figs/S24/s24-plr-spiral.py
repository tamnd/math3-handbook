"""S24, Chapter 7, fig:plr-spiral (03-plr-curves.md).

The Archimedean spiral r = theta / (2 pi) for 0 <= theta <= 6 pi. On the ray at pi/4 its points are at the distances
1/8, 1 1/8 and 2 1/8, one apart.
"""
import math

from mhb.figlib import figure


def pt(t):
    r = t / (2 * math.pi)
    return (r * math.cos(t), r * math.sin(t))


AL = math.pi / 4
CROSS = [pt(AL + 2 * math.pi * k) for k in range(3)]
assert abs(math.hypot(*CROSS[0]) - 0.125) < 1e-12 and abs(math.dist(CROSS[1], CROSS[2]) - 1) < 1e-12

ALT = ("Axes with a spiral that starts at the pole and makes three turns counterclockwise, ending at the distance 3 on "
       "the positive x-axis. A dashed ray from the pole at the angle pi/4 meets the spiral at three marked points, "
       "equally spaced.")


@figure("s24-plr-spiral", size=(3.0, 3.0), aspect="equal", alt=ALT)
def spiral(c):
    c.axes(-3.0, 3.2, -3.0, 3.0, xticks=(-2, -1, 1, 2, 3), yticks=(-2, -1, 1, 2),
           xticklabels=("-2", "-1", "", "", ""))
    for x in (1, 2, 3):   # the spiral meets the axis here from below on the left, so the numbers go to the right
        c.label((x, 0), str(x), pos="below right", size="footnotesize", gap=1.5)
    n = 900
    c.curve([pt(6 * math.pi * i / n) for i in range(n + 1)])
    c.helper((0, 0), (3.0 * math.cos(AL), 3.0 * math.sin(AL)))
    labs = [r"\tfrac{1}{8}", r"1\tfrac{1}{8}", r"2\tfrac{1}{8}"]
    for q, s, ps in zip(CROSS, labs, ("below right", "right", "right")):
        c.point(q, s, pos=ps, size="footnotesize")
