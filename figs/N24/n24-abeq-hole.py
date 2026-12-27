"""N24, Chapter 4, fig:abeq-hole. A disc and lines that miss it.

The light region is the set where f is not 0, and f is unknown in the dark disc. The program checks that each line has
a distance from the center that is larger than the radius of the disc.
"""

import math

from mhb.figlib import FULL, figure

A = 0.5
LINES = ((20, 0.62), (75, 0.8), (118, 0.6), (165, 0.95), (205, 0.66), (248, 0.72), (292, 0.6), (335, 0.86))
assert all(p > A for _, p in LINES)


def edge(a):
    r = 1.15 + 0.1 * math.cos(2 * a - 0.6) + 0.05 * math.sin(3 * a)
    return r * 1.22 * math.cos(a), r * math.sin(a)


assert min(math.hypot(*edge(i / 100)) for i in range(629)) > 2 * A

ALT = ("A light region with a dark disc in its middle. Eight straight lines in different directions cross the light "
       "region, and none of them meets the disc.")


@figure("n24-abeq-hole", size=(FULL * 0.62, 2.5), alt=ALT)
def hole(c):
    c.view(-1.8, 1.8, -1.35, 1.35)
    c.region([edge(2 * math.pi * i / 120) for i in range(120)], color="series1", k=0.86)
    for deg, p in LINES:
        n = (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
        c.segment(*[(p * n[0] - s * n[1], p * n[1] + s * n[0]) for s in (-4, 4)], color="series2", width=0.7)
    c.circle((0, 0), A, color="series1", width=0.8, fill="series1!65")
