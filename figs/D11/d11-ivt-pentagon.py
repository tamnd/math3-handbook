"""D11, Chapter 2, fig:ivt-pentagon. A turn of the pentagon game of USAMO 2011, Problem 2, and its weighted sum.

The vertices carry the weights 0 to 4 in order round the pentagon. A turn at vertex 0 with the amount m adds 2m
there and takes m from each of the vertices 2 and 3, which form the side opposite vertex 0. The method: the program
makes the turn with m = 100 and checks that the sum stays 2011 and that the weighted sum of the vertices stays 3
modulo 5.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import on_circle  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

BEFORE = [400, 401, 402, 404, 404]
M = 100
AFTER = list(BEFORE)
AFTER[0] += 2 * M
AFTER[2] -= M
AFTER[3] -= M


def weight(x):
    return sum(i * v for i, v in enumerate(x)) % 5


assert sum(BEFORE) == sum(AFTER) == 2011
assert weight(BEFORE) == weight(AFTER) == 3
assert not {2, 3} & {1, 4}  # the side 2, 3 is opposite vertex 0: neither end is a neighbour of 0

P = on_circle([90 - 72 * i for i in range(5)], r=0.8)
ALT = ("Two regular pentagons with vertices numbered 0 to 4 clockwise from the top. The left one carries 400, 401, "
       "402, 404 and 404, with vertex 0 shaded and the side from vertex 2 to vertex 3 marked. The right one, after "
       "the turn with m = 100, carries 600, 401, 302, 304 and 404. Under each: sum 2011, weighted sum 3 modulo 5.")


@figure("d11-ivt-pentagon", size=(FULL, 2.1), panels=2, alt=ALT)
def pentagon(left, right):
    for c, x, title in ((left, BEFORE, "before"), (right, AFTER, r"after the turn at 0 with $m = 100$")):
        c.polygon(P, color="ink", width=0.7)
        if c is left:
            c.segment(P[2], P[3], color="accent", width=2.0)
        for i, p in enumerate(P):
            c.point(p, color="accent" if i == 0 else "ink", r=2.2)
            c.label(p, rf"{x[i]}", pos=90 - 72 * i, size="footnotesize")
            c.label((0.55 * p[0], 0.55 * p[1]), str(i), pos="center", size="scriptsize", color="muted")
        c.text((0, -1.15), title, size="footnotesize")
        c.label((0, -1.45), rf"\text{{sum }} {sum(x)},\quad \textstyle\sum i\,x_i \equiv {weight(x)} \pmod 5",
                pos="center", size="footnotesize")
