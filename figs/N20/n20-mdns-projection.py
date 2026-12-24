"""N20, Chapter 5, fig:mdns-projection. The third stage of C x C and its projections in the directions 0 and pi/4.

The program checks that the first shadow is the third stage of the Cantor set, with 8 intervals, and that the shadows of the 64 squares
in the direction pi/4 cover an interval of length sqrt(2).
"""

import math

from mhb.figlib import FULL, figure

A = [0.0]
for _ in range(3):
    A = [x / 3 for x in A] + [(x + 2) / 3 for x in A]
A.sort()
E = 1 / 27
SQ = [(x, y) for x in A for y in A]
R2 = math.sqrt(2)


def union(parts):
    out = []
    for a, b in sorted(parts):
        if out and a <= out[-1][1] + 1e-9:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


SHADOW0 = union([(x, x + E) for x, _ in SQ])
SHADOW1 = union([((x + y) / R2, (x + y + 2 * E) / R2) for x, y in SQ])
assert len(SHADOW0) == 8 and math.isclose(sum(b - a for a, b in SHADOW0), (2 / 3) ** 3)
assert len(SHADOW1) == 1 and abs(SHADOW1[0][0]) < 1e-12 and math.isclose(SHADOW1[0][1], R2)
ALT = ("64 tiny squares in groups of four, the third stage of the product of two Cantor sets. Below them a horizontal line carries 8 "
       "short thick intervals, the shadow in the direction 0. At the lower right a line that rises at 45 degrees carries one "
       "thick interval without gaps, the shadow in the direction pi/4.")


@figure("n20-mdns-projection", size=(FULL * 0.65, 2.9), alt=ALT)
def draw(c):
    off = 1.02
    base = (off / R2, -off / R2)

    def on(t):
        return base[0] + t / R2, base[1] + t / R2

    for x, y in ((0, 0), (1, 1)):
        c.segment((x, y), on((x + y) / R2), color="muted", width=0.5, dash="dashed")
    for x in (0, 1):
        c.segment((x, 0), (x, -0.16), color="muted", width=0.5, dash="dashed")
    for x, y in SQ:
        c.region([(x, y), (x + E, y), (x + E, y + E), (x, y + E)], color="series1", k=0.0)
    c.segment((-0.1, -0.16), (1.08, -0.16), color="ink", width=0.5)
    for a, b in SHADOW0:
        c.segment((a, -0.16), (b, -0.16), color="series2", width=3.0)
    c.segment(on(-0.1), on(R2 + 0.1), color="ink", width=0.5)
    c.segment(on(0), on(R2), color="series2", width=3.0)
    c.label((-0.1, -0.16), r"\theta = 0", pos="left", gap=4)
    c.label(on(R2 + 0.1), r"\theta = \tfrac{\pi}{4}", pos="above", gap=4)
