"""G8, Chapter 6, fig:hori-balls.

Closed balls of the radii 0.5, 1 and 1.5 around p = 0. (a) In the plane. (b) In the plane without the point o = (1, 0).
There the distance of two points is still the Euclidean distance, so each ball is a disc, without o when the radius is
1 or more. The dashed line holds the points behind o. The program checks the distance from p to o.
"""

import math

from mhb.figlib import FULL, figure

RADII = (0.5, 1.0, 1.5)
O = (1.0, 0.0)
assert math.dist((0, 0), O) == RADII[1]
ALT = ("Two pictures with three circles around a point p. In the right one a hollow point o lies on the middle circle, and "
       "a dashed line starts at o and runs away from p.")


def balls(ax):
    for r, k in zip(reversed(RADII), (0.88, 0.76, 0.6)):
        ax.region(circle(r), color="series1", k=k, edge="series1", width=0.8)
    for r, t in zip(RADII, ("0.5", "1", "1.5")):
        z = (r * math.cos(math.radians(115)), r * math.sin(math.radians(115)))
        ax.label(z, t, pos="above", size="footnotesize", gap=1.5)
    ax.point((0, 0), "p", pos="below")


def circle(r, n=120):
    return [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n)]


@figure("g8-hori-balls", size=(FULL, 2.4), panels=2, share=True, alt=ALT)
def picture(a, b):
    balls(a)
    balls(b)
    b.path([O, (1.9, 0)], color="series2", width=1.1, dash="dashed")
    b.point(O, "o", pos="below left", hollow=True)
    a.view(-1.6, 1.95, -1.6, 1.75)
    b.view(-1.6, 1.95, -1.6, 1.75)
