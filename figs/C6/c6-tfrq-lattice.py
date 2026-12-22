"""C6, Chapter 6, fig:tfrq-lattice. Three lattices for the Gaussian window, with the box of each atom.

The window has the spread sigma = 1/(2 sqrt pi), and its transform has the spread 1/(4 pi sigma), which is the same
number 0.2821. So each box is a square of side 0.5642 and area 1/pi. The step b is 1, and a = 1/2, 1, 2. Boxes of
neighbors in a row overlap only for a = 1/2, since 1/2 < 0.5642 < 1. The program checks this.
"""

import math

from mhb.figlib import FULL, figure

S = 1 / (2 * math.sqrt(math.pi))
STEPS = (0.5, 1, 2)
assert abs(S - 1 / (4 * math.pi * S)) < 1e-15 and abs(4 * S * S - 1 / math.pi) < 1e-15
assert [a < 2 * S for a in STEPS] == [True, False, False] and 1 > 2 * S

ALT = ("Three panels with the axes x and xi and squares of side 0.5642 around the points (na, m). Left: a = 1/2, and the "
       "squares of a row overlap. Middle: a = 1, with gaps between the squares. Right: a = 2, with large gaps.")


@figure("c6-tfrq-lattice", size=(FULL * 0.95, 1.8), panels=3, alt=ALT)
def lattice(*panels):
    e = 2.4
    for c, a in zip(panels, STEPS, strict=True):
        c.axes(-e, e, -e, e, xlabel="x", ylabel=r"\xi", xticks=[-2, -1, 0, 1, 2], yticks=[-2, -1, 0, 1, 2],
               over=0.25, origin=(-e, -e))
        k = int(2 / a)
        for n in range(-k, k + 1):
            for m in range(-2, 3):
                x = n * a
                box = [(x - S, m - S), (x + S, m - S), (x + S, m + S), (x - S, m + S)]
                c.region(box, color="accent")
                c.polygon(box, color="accent", width=0.6)
                c.point((x, m), color="ink", r=0.9)
