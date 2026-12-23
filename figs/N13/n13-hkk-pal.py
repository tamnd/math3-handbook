"""N13, Chapter 12, fig:hkk-pal. A join of Pal between two unit needles on parallel lines, with the angle 12 degrees.

The program checks the area of the two sectors and that the crossing line meets the second line in A'.
"""

import math

from mhb.figlib import FULL, figure

PHI, H = math.radians(12), 0.36
B = (H / math.tan(PHI), H)          # the point A'
assert abs(2 * PHI / 2 - 0.209) < 5e-4
assert abs(math.hypot(*B) - H / math.sin(PHI)) < 1e-12


def sector(p):
    a = [math.pi + PHI * j / 20 for j in range(21)]
    return [p] + [(p[0] + math.cos(t), p[1] + math.sin(t)) for t in a]


ALT = ("Two horizontal parallel lines, the right one a little higher. A thick needle lies on each. A slanted line crosses the lower line "
       "at A and the upper one at A'. At each of the two points a thin shaded sector of radius 1 opens to the left.")


@figure("n13-hkk-pal", size=(FULL * 0.95, 1.25), alt=ALT)
def pal(c):
    c.path([(-2.3, 0), (0, 0)], color="muted", width=0.7)
    c.path([(B[0] - 1, H), (3.1, H)], color="muted", width=0.7)
    c.path([(-math.cos(PHI), -math.sin(PHI)), B], color="muted", width=0.7)
    for p in ((0, 0), B):
        c.region(sector(p), color="accent", k=0.6)
        c.path(sector(p), color="accent", width=0.6, closed=True)
    c.segment((-2.25, 0), (-1.25, 0), color="accent", width=2.4)
    c.segment((2.05, H), (3.05, H), color="accent", width=2.4)
    c.label((-1.75, 0), "I", pos="above", size="small")
    c.label((2.55, H), "I'", pos="above", size="small")
    c.point((0, 0), "A", pos="above", size="small")
    c.point(B, "A'", pos="above", size="small")
    c.label((-1, -0.1), r"\varphi", pos="left", size="small")
