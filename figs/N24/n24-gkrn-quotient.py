"""N24, Chapter 11, fig:gkrn-quotient. The Fredholm operators over the Calkin algebra, as a picture of sets.

A point of the upper box stands for an operator, and a vertical line for all operators that differ by a compact operator.
The strips are unions of vertical lines, since the Fredholm property and the index do not change along such a line. The
invertible operators meet each vertical line of the strip of index 0, but do not contain any of these lines. The program
checks this for the drawn shape.
"""

import math

from mhb.figlib import FULL, figure

STRIPS = [(0.9, 2.7, "-1", "series2"), (3.6, 6.4, "0", "series1"), (7.3, 9.1, "1", "series2")]
HEIGHT = 4.0
K = 0.35                                                       # the line of the compact operators


def low(x):
    return 0.95 + 0.25 * math.sin(2.1 * x)


def high(x):
    return 2.55 + 0.3 * math.cos(1.7 * x)


XS = [3.6 + 2.8 * i / 80 for i in range(81)]
assert all(0.5 < low(x) < high(x) - 1 and high(x) < HEIGHT - 0.9 for x in XS)
assert all(p[1] < q[0] for p, q in zip(STRIPS, STRIPS[1:])) and K < STRIPS[0][0]

ALT = ("Above, a wide box for the bounded operators with three vertical strips, marked index -1, index 0 and index 1. In "
       "the middle strip a wavy band from its left side to its right side is marked invertible. A vertical line at the left of "
       "the strips is marked compact. Below, a horizontal line for the Calkin algebra with three thick intervals under the "
       "strips and a point 0 under the line of compact operators.")


@figure("n24-gkrn-quotient", size=(FULL * 0.85, 2.7), alt=ALT)
def picture(c):
    c.view(-0.1, 10.1, -1.75, 4.6)
    c.polygon([(0, 0), (10, 0), (10, HEIGHT), (0, HEIGHT)], color="muted", width=0.6)
    for x0, x1, name, color in STRIPS:
        c.region([(x0, 0), (x1, 0), (x1, HEIGHT), (x0, HEIGHT)], color=color, k=0.8)
        c.text(((x0 + x1) / 2, 3.6), f"index ${name}$", pos="center", size="footnotesize")
        c.segment((x0, -1.0), (x1, -1.0), color=color, width=2.4)
    c.region([(x, low(x)) for x in XS] + [(x, high(x)) for x in XS[::-1]], color="series1", k=0.5)
    c.text((5.0, 1.75), "invertible", pos="center", size="footnotesize")
    c.segment((0, -1.0), (10, -1.0), color="ink", width=0.7)
    c.segment((K, 0), (K, HEIGHT), color="ink", width=0.9)
    c.arrow((K, -0.1), (K, -0.85), color="ink", width=0.7)
    c.arrow((5.0, -0.1), (5.0, -0.85), color="ink", width=0.7)
    c.point((K, -1.0), color="ink", r=1.8)
    c.label((K, -1.0), "[0]", pos="below", size="scriptsize", gap=3)
    c.text((K, HEIGHT), "compact", pos="above", size="scriptsize", gap=3)
    c.label((8.2, HEIGHT), "B(H)", pos="above", size="footnotesize", gap=3)
    c.label((8.2, -1.0), r"B(H)/\mathcal{K}", pos="below", size="footnotesize", gap=4)
