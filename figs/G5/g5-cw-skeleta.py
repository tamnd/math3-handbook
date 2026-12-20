"""G5, Chapter 5, fig:cw-skeleta. The skeleta of the product structure on the torus with 4, 8 and 4 cells.

The square [0, 2]^2 stands for the torus, with opposite sides glued. Each factor circle has the 0-cells 0 and 1 and the
1-cells (0, 1) and (1, 2). (a) The 0-skeleton: the 9 grid points fall into the 4 classes v_{ij}, with i and j the
coordinates modulo 2. (b) The 1-skeleton: the 12 grid segments fall into 8 classes. (c) The four squares, the 2-cells.
The program counts the classes and checks 4 - 8 + 4 = 0.
"""

import numpy as np

from mhb.figlib import FULL, figure

PTS = [(i, j) for i in range(3) for j in range(3)]
V = {(i % 2, j % 2) for i, j in PTS}
H = [((i, j), (i + 1, j)) for i in range(2) for j in range(3)]
W = [((i, j), (i, j + 1)) for i in range(3) for j in range(2)]
E = {("h", i, j % 2) for (i, j), _ in H} | {("v", i % 2, j) for (i, j), _ in W}
F = {(i, j) for i in range(2) for j in range(2)}
assert (len(V), len(E), len(F)) == (4, 8, 4)
assert len(V) - len(E) + len(F) == 0

ALT = ("Three squares, each standing for the torus with opposite sides glued. The first has nine dots at the grid "
       "points, labelled with four names v zero zero, v one zero, v zero one and v one one. The second adds the twelve "
       "grid segments. The third shades the four small squares.")


def frame(c):
    c.polygon([(0, 0), (2, 0), (2, 2), (0, 2)], color="muted", width=0.5, dash="dashed")


def dots(c, labels):
    for i, j in PTS:
        c.point((i, j), r=2.0, color="accent")
        if labels:
            pos = {0: "below", 1: "below", 2: "above"}[j] + {0: " left", 1: " right", 2: " right"}[i]
            c.label((i, j), f"v_{{{i % 2}{j % 2}}}", pos=pos, size="scriptsize")


@figure("g5-cw-skeleta", size=(FULL * 0.95, 1.65), panels=3, alt=ALT)
def plot(a, b, c):
    frame(a)
    dots(a, True)
    for p, q in H + W:
        b.segment(p, q, color="ink", width=1.0)
        c.segment(p, q, color="ink", width=0.8)
    dots(b, False)
    for i, j in F:
        c.region([(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)], color="accent")
        c.label((i + 0.5, j + 0.5), f"e^2_{{{2 * j + i + 1}}}", pos="center", size="scriptsize")
    dots(c, False)
