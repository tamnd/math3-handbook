"""C6, Chapter 4, fig:fltr-rotations. Four rotated copies of an arc cover the unit circle.

The arc is 0.7 <= omega <= 2.5 of length 1.8 > 2 pi/4. The copies turned by the multiples of pi/2 cover the circle; the
program checks it."""

import math

from mhb.figlib import FULL, figure

A, B, Q = 0.7, 2.5, 4
for i in range(3600):
    w = 2 * math.pi * i / 3600
    assert any((w - 2 * math.pi * j / Q - A) % (2 * math.pi) < B - A for j in range(Q))

ALT = ("Left: the unit circle with a thick arc between the angles 0.7 and 2.5. Right: the same circle with four arcs of "
       "this length at slightly different distances from the center, each turned by a quarter of a full turn against "
       "the one before. Together they cover every angle.")
STYLE = [("series1", "solid"), ("series2", "solid"), ("series3", "solid"), ("series4", "solid")]


def arc(r, a, b):
    return [(r * math.cos(a + (b - a) * i / 80), r * math.sin(a + (b - a) * i / 80)) for i in range(81)]


@figure("c6-fltr-rotations", size=(FULL * 0.72, 1.95), panels=2, share=False, alt=ALT)
def rotations(left, right):
    for c in (left, right):
        c.view(-1.5, 1.5, -1.45, 1.45)
        c.polyline(arc(1, 0, 2 * math.pi), color="muted", width=0.6)
        c.point((0, 0), r=1.2)
    left.polyline(arc(1, A, B), color="series1", width=2.2)
    left.label((1.0 * math.cos(1.6), math.sin(1.6)), "\\hat h = 0", pos="above", size="scriptsize", gap=4)
    for t, s, p in ((A, r"e^{i\alpha}", "right"), (B, r"e^{i\beta}", "left")):
        left.point((math.cos(t), math.sin(t)), r=1.4)
        left.label((math.cos(t), math.sin(t)), s, pos=p, size="scriptsize", gap=4)
    left.caption = "one arc"
    for j, (col, dash) in enumerate(STYLE):
        t = 2 * math.pi * j / Q
        right.polyline(arc(1.06 + 0.1 * (j % 2), A + t, B + t), color=col, dash=dash, width=2.0)
    right.caption = "four turned copies"
