"""G13, Chapter 4, fig:fpr-opening. The solutions of x^2 + y^2 = 1 in R and in the fields with 5, 7 and 11 elements.

The program finds the solutions by a search over all pairs and checks their numbers, 4, 8 and 12.
"""

import math

from mhb.figlib import FULL, figure

COUNTS = {5: 4, 7: 8, 11: 12}
SOL = {p: {(x, y) for x in range(-(p // 2), p // 2 + 1) for y in range(-(p // 2), p // 2 + 1)
           if (x * x + y * y - 1) % p == 0} for p in COUNTS}
assert all(len(SOL[p]) == n for p, n in COUNTS.items())

ALT = ("Four pictures in a row. The first is the unit circle in the real plane. The other three are square grids of 5, 7 and 11 "
       "points in each direction, and the pairs with x^2 + y^2 = 1 are marked. There are 4 marked pairs for 5, 8 for 7 and "
       "12 for 11.")


@figure("g13-fpr-opening", size=(FULL, 1.75), panels=4, alt=ALT)
def opening(a, b, c, d):
    a.segment((-1, 0), (1, 0), color="muted", width=0.5)
    a.segment((0, -1), (0, 1), color="muted", width=0.5)
    a.curve([(0.75 * math.cos(s * math.pi / 60), 0.75 * math.sin(s * math.pi / 60)) for s in range(121)], width=1.2)
    a.label((0, -1.35), r"\mathbb{R}", pos="center")
    for w, p in ((b, 5), (c, 7), (d, 11)):
        h = p // 2
        for x in range(-h, h + 1):
            for y in range(-h, h + 1):
                if (x, y) in SOL[p]:
                    w.point((x / h, y / h), color="accent", r=2.3)
                else:
                    w.point((x / h, y / h), color="grey", r=0.6)
        w.label((0, -1.35), rf"\mathbb{{F}}_{{{p}}}", pos="center")
