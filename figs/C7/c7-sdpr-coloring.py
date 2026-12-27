"""C7, Chapter 11, fig:sdpr-coloring. Three directions for three colors, and the regions of two random lines.

Panel (b) uses the vectors of the cycle with five vertices, 144 degrees from each vertex to the next one. The program checks
that all neighbors have an angle of at least 120 degrees, that the lines make four regions, and that exactly one edge has
both ends in the same region."""

import math

from mhb.figlib import WIDE, figure

DEG = [(90 + 144 * i) % 360 for i in range(5)]
EDGES = [(i, (i + 1) % 5) for i in range(5)]
LINES = (80, 62)          # dashed, dotted


def at(deg, r=1.0):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


def region(d):
    return tuple(math.sin(math.radians(d - x)) > 0 for x in LINES)


for i, j in EDGES:
    assert math.cos(math.radians(DEG[i] - DEG[j])) < -0.5
assert len({region(d + 0.5) for d in range(360)}) == 4
BAD = [e for e in EDGES if region(DEG[e[0]]) == region(DEG[e[1]])]
assert BAD == [(0, 1)]
MIDDLE = {1: 161, 2: 251, 3: 341, 4: 71}   # a direction in each region
assert len({region(d) for d in MIDDLE.values()}) == 4

ALT = ("Two panels. (a) Three arrows from the center of a circle with angles of 120 degrees between them, with the numbers "
       "1, 2 and 3. (b) A circle with five dots, the tips of five unit vectors. Thin lines join the neighbors and make a "
       "star with five points. A dashed and a dotted line through the center make two wide and two narrow regions, with "
       "the numbers 1 to 4. The two dots at the ends of the one thick line are both in the region 1.")


@figure("c7-sdpr-coloring", size=(WIDE, 2.3), panels=2, alt=ALT)
def coloring(a, b):
    for c in (a, b):
        c.view(-1.4, 1.4, -1.35, 1.35)
        c.circle((0, 0), 1, color="light", width=0.6)
    for k, col in enumerate(("series1", "series2", "series3")):
        a.arrow((0, 0), at(90 + 120 * k), color=col, width=1.3)
        a.label(at(90 + 120 * k, 1.15), str(k + 1), pos="center")
        a.arc((0, 0), 0.25, 90 + 120 * k, 210 + 120 * k, color="muted", width=0.5)
    a.label(at(30, 0.28), r"120^\circ", pos="above right", gap=0)
    for i, j in EDGES:
        b.segment(at(DEG[i]), at(DEG[j]), color="series2" if (i, j) in BAD else "muted", width=2.2 if (i, j) in BAD else 0.6)
    b.segment(at(LINES[0], 1.3), at(LINES[0] + 180, 1.3), color="ink", width=0.9, dash="dashed")
    b.segment(at(LINES[1], 1.3), at(LINES[1] + 180, 1.3), color="ink", width=1.1, dash="dotted")
    for d in DEG:
        b.point(at(d), color="ink", r=2.3)
    for k, d in MIDDLE.items():
        b.label(at(d, 1.17 if k in (2, 4) else 0.62 if k == 1 else 0.7), str(k), pos="center", color="accent")
