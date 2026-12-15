"""A3, Chapter 7, fig:sdp-affine-line. Three maps of the affine group of Z/5.

The five residues sit on a circle. An arrow goes from x to f(x). The translation x -> x + 1 is one 5-cycle. The
multiplication x -> 2x fixes 0 and moves 1, 2, 4, 3 in a 4-cycle, since 2 has order 4 in U(5). The map x -> 2x + 1 is
the multiplication followed by the translation; it fixes 4, the solution of 2x + 1 = x, and moves the other residues in
a 4-cycle. The program computes the arrows from the formulas.
"""

import math

from mhb.figlib import FULL, figure

P = 5
MAPS = [(1, 1, r"$x \mapsto x + 1$"), (2, 0, r"$x \mapsto 2x$"), (2, 1, r"$x \mapsto 2x + 1$")]
assert [x for x in range(P) if (2 * x + 1) % P == x] == [4]

POS = [(math.cos(math.radians(90 - 72 * k)), math.sin(math.radians(90 - 72 * k))) for k in range(P)]

ALT = ("Three circles of five points labelled 0 to 4 clockwise from the top. Left: arrows from each point to the next, "
       "one cycle. Middle: 0 has a loop, and arrows go 1 to 2 to 4 to 3 to 1. Right: 4 has a loop, and arrows go 0 to 1 "
       "to 3 to 2 to 0.")


def chord(c, p, q, color):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    c.path([(p[0] + 0.17 * dx / L, p[1] + 0.17 * dy / L), (q[0] - 0.17 * dx / L, q[1] - 0.17 * dy / L)],
           color=color, width=0.8, arrow="->")


@figure("a3-sdp-affine-line", size=(FULL, 2.0), panels=3, alt=ALT)
def affine(*panels):
    for c, (a, b, cap) in zip(panels, MAPS):
        c.circle((0, 0), 1.0, color="light", width=0.4)
        for x in range(P):
            y = (a * x + b) % P
            if y == x:
                p = POS[x]
                c.circle((1.22 * p[0], 1.22 * p[1]), 0.2, color="series2", width=0.7)
            else:
                chord(c, POS[x], POS[y], "series1")
            c.point(POS[x], r=1.6)
            p = POS[x]
            c.label((1.55 * p[0], 1.5 * p[1]) if y == x else (1.25 * p[0], 1.22 * p[1]), str(x), pos="center",
                    size="footnotesize")
        c.caption = cap
