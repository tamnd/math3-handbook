"""D2, Chapter 5, fig:ptid-pentagonal-numbers. The pentagonal numbers 1, 5, 12, 22 as nested pentagons of dots.

The pentagon number k is regular, with k dots on each side spaced one unit apart, and all the pentagons share one
corner and the two sides at it. The method: the program places the dots of the pentagons for k = 1 to 4, merges the
dots that coincide, and checks that the union of the first k pentagons has k(3k - 1)/2 dots, so that the layers
add 1, 4, 7 and 10 dots.
"""

import math

from mhb.figlib import WIDE, figure, style

# the corners of a regular pentagon with the side 1, the first corner at the origin, going anticlockwise
ANG = [math.radians(-90 + 54 + 72 * i) for i in range(5)]
CORNERS = [(0.0, 0.0)]
for a in ANG[:4]:
    x, y = CORNERS[-1]
    CORNERS.append((x + math.cos(a), y + math.sin(a)))


def dots(k):
    """The dots on the boundary of the pentagon with k dots on each side."""
    s = k - 1
    pts = []
    for i in range(5):
        (x0, y0), (x1, y1) = CORNERS[i], CORNERS[(i + 1) % 5]
        for t in range(max(s, 1)):
            pts.append((s * (x0 + (x1 - x0) * t / max(s, 1)), s * (y0 + (y1 - y0) * t / max(s, 1))))
    return pts


def key(p):
    return (round(p[0], 6), round(p[1], 6))


LAYERS, SEEN = [], set()
for k in range(1, 5):
    new = [p for p in dots(k) if key(p) not in SEEN]
    new = list({key(p): p for p in new}.values())
    SEEN |= {key(p) for p in new}
    LAYERS.append(new)
    assert len(SEEN) == k * (3 * k - 1) // 2
assert [len(layer) for layer in LAYERS] == [1, 4, 7, 10]
COLS = ["series1", "series2", "series3", "series4"]

ALT = ("Four nested regular pentagons that share their bottom left corner. The dots on their sides are coloured by "
       "pentagon: 1 dot, then 4 more, then 7 more, then 10 more, for totals of 1, 5, 12 and 22.")


@figure("d2-ptid-pentagonal-numbers", size=(WIDE, 2.3), alt=ALT)
def pentagons(c):
    for k in range(2, 5):
        s = k - 1
        c.polygon([(s * x, s * y) for (x, y) in CORNERS], color=COLS[k - 1], width=style.CTRL)
    for k, layer in enumerate(LAYERS):
        for p in layer:
            c.point(p, color=COLS[k], r=2.2)
    for k, n in enumerate([1, 5, 12, 22]):
        c.label((5.0, 2.9 - 0.75 * k), rf"k = {k + 1}:\ {n}", pos="right", color=COLS[k], size="footnotesize")
