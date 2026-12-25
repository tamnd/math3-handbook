"""T2, Chapter 10, fig:dzet-count. An ellipse with center 0, the lattice points inside it, and the cells on its boundary.

A cell is z + [0,1)^2. The program finds the cells inside and the cells that meet the ellipse, and checks that the
number of lattice points and the area both lie between the two counts.
"""

import math

from mhb.figlib import figure

A, B, PHI = 5.3, 3.1, math.radians(24)


def q(x, y):
    u, v = x * math.cos(PHI) + y * math.sin(PHI), -x * math.sin(PHI) + y * math.cos(PHI)
    return (u / A) ** 2 + (v / B) ** 2


def edge(i, j):                                        # sample points on the border of the cell (i, j)
    k = 400
    return [p for t in range(k + 1) for p in ((i + t / k, j), (i + t / k, j + 1), (i, j + t / k), (i + 1, j + t / k))]


CELLS = [(i, j) for i in range(-7, 7) for j in range(-6, 6)]
VALUES = {z: [q(x, y) for x, y in edge(*z)] for z in CELLS}
FULL_CELLS = [z for z in CELLS if max(VALUES[z]) < 1]
SHADED = [z for z in CELLS if min(VALUES[z]) < 1 < max(VALUES[z])]
POINTS = [z for z in CELLS if q(*z) <= 1]
AREA = math.pi * A * B
N1, N2 = len(FULL_CELLS), len(FULL_CELLS) + len(SHADED)
assert N1 <= len(POINTS) <= N2 and N1 < AREA < N2
assert all(abs(q(*z) - 1) > 0.01 for z in CELLS)

ALT = (f"A tilted ellipse over a square grid. The {len(SHADED)} grid cells that the curve meets are shaded and form a ring. "
       f"The {len(POINTS)} grid points inside the ellipse are large.")


@figure("t2-dzet-count", size=(3.2, 2.5), alt=ALT)
def plot(c):
    c.view(-6.1, 6.1, -4.6, 4.6)
    for i, j in SHADED:
        c.region([(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)], color="accent", k=0.72)
    for i in range(-6, 7):
        c.segment((i, -4.5), (i, 4.5), color="light", width=0.4)
    for j in range(-4, 5):
        c.segment((-6, j), (6, j), color="light", width=0.4)
    c.polyline([(A * math.cos(PHI) * math.cos(t) - B * math.sin(PHI) * math.sin(t),
                 A * math.sin(PHI) * math.cos(t) + B * math.cos(PHI) * math.sin(t))
                for t in [2 * math.pi * k / 160 for k in range(160)]], color="accent", width=1.2, closed=True)
    for z in POINTS:
        c.point(z, color="ink", r=1.6)
    c.point((0, 0), color="ink", r=1.6)
    c.label((0, 0), "0", pos="below right", size="footnotesize", halo=True)
