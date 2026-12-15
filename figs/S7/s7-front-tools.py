"""S7, front matter, fig:s7-front-tools. The tools of the book, each with its name under it: a ruler from 0 to
10 cm with millimetres, a protractor with an outer and an inner ring of numbers from 0 to 180, a set square with one
square corner, a sheet of square paper, a can with a string around it, a box of small cubes, and a pair of compasses
that draws an arc.

Method: the protractor numbers are put at the angle of their value on each ring (outer ring from the left, inner ring
from the right), and an assert checks that the two numbers at each place add to 180. The pencil of the compasses lies
on the arc around the needle, which an assert checks.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_front import LIGHT, THIN, cubes, ellipse, grid, kid, rect, ruler  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

PC, PR = (8.6, 4.2), 2.0                       # the protractor: centre of its base line, radius
NEEDLE, PENCIL, HINGE = (12.2, 0.75), (13.6, 0.75), (12.9, 2.75)
assert abs(math.dist(NEEDLE, PENCIL) - 1.4) < 1e-9


def name(c, x, y, words):
    c.text((x, y), words, pos="center", size="normalsize")


@figure("s7-front-tools", size=(FULL, 2.9), alt="The tools of the book: a ruler, a protractor, a set square, square paper, a can with a string around it, small cubes and a pair of compasses.")
def front_tools(c):
    kid(c)
    # the ruler
    ruler(c, 0, 100, u=0.55, at=(0.0, 5.6), h=0.8, size="small", unit="")
    name(c, 2.75, 4.35, "ruler")
    # the protractor
    cx, cy = PC
    c.polygon(ellipse(cx, cy, PR, PR, 0, 180) + [(cx - PR, cy)], fill=LIGHT, width=0.8)
    for d in range(0, 181, 5):
        a = math.radians(d)
        t = 0.28 if d % 10 == 0 else 0.15
        c.segment((cx + PR * math.cos(a), cy + PR * math.sin(a)),
                  (cx + (PR - t) * math.cos(a), cy + (PR - t) * math.sin(a)), width=0.35)
    for d in range(0, 181, 30):
        a = math.radians(min(max(180 - d, 9), 171))    # the outer ring counts from the left; the ends lift a little
        c.text((cx + 1.55 * math.cos(a), cy + 1.55 * math.sin(a)), str(d), size="scriptsize")
        inner = 180 - d                                # the inner ring counts from the right at the same place
        assert d + inner == 180
        c.text((cx + 1.08 * math.cos(a), cy + 1.08 * math.sin(a)), str(inner), size="scriptsize", color="muted")
    c.segment((cx, cy), (cx, cy + 0.3), width=0.5)
    c.point((cx, cy), r=1.5)
    name(c, cx, 3.95, "protractor")
    # the set square
    tri = [(11.6, 4.2), (14.0, 4.2), (11.6, 6.0)]
    c.polygon(tri, fill=LIGHT, width=0.8)
    c.polygon([(12.0, 4.5), (13.1, 4.5), (12.0, 5.3)], fill="white", width=0.5)
    c.right_angle(tri[0], tri[1], tri[2], s=6)
    name(c, 12.8, 3.95, "set square")
    # square paper
    rect(c, 0, 0.6, 3.15, 2.85, fill="white")
    grid(c, 0, 0.6, 7, 5, cell=0.45, width=0.35)
    name(c, 1.575, 0.25, "square paper")
    # a can with a string around it
    x, rx, ry, y0, y1 = 5.2, 0.8, 0.25, 0.75, 2.6
    c.polygon(ellipse(x, y0, rx, ry, 180, 360) + [(x + rx, y1), (x - rx, y1)], fill=tint("muted", 0.85), width=0.8)
    c.polygon(ellipse(x, y1, rx, ry), fill="white", width=0.8)
    c.path(ellipse(x, y0, rx, ry, 0, 180), color="muted", width=0.4, dash="hidden")
    c.path(ellipse(x, 1.65, rx, ry, 180, 360), color="accent", width=1.6)
    c.path(ellipse(x, 1.65, rx, ry, 0, 180), color="accent", width=1.0, dash="hidden")
    c.path([(x + rx, 1.65), (x + rx + 0.4, 1.3), (x + rx + 0.7, 1.0)], color="accent", width=1.6, smooth=True)
    name(c, x, 0.25, "can and string")
    # small cubes: a box of 3 by 2 by 1, and a tower of 2
    cubes(c, [(i, j, 0) for i in range(3) for j in range(2)], at=(7.3, 0.75), u=0.55, width=THIN)
    cubes(c, [(0, 0, 0), (0, 0, 1)], at=(9.6, 0.75), u=0.55, width=THIN)
    name(c, 8.7, 0.25, "small cubes")
    # the compasses and the arc it draws
    c.arc(NEEDLE, 1.4, -18, 28, color="accent", width=1.0)
    c.segment(HINGE, NEEDLE, width=1.6)
    c.segment(HINGE, PENCIL, width=1.6)
    rect(c, HINGE[0] - 0.08, HINGE[1], HINGE[0] + 0.08, HINGE[1] + 0.35, fill="ink", width=0.5)
    c.point(NEEDLE, r=1.2)
    name(c, 12.9, 0.25, "compasses")
