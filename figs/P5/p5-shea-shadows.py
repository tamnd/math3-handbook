"""P5, Chapter 3, fig:shea-shadows. Twelve cells with their shadows on the floor and on two walls.

The cells stand over four floor cells in the form of an L, with the heights 0, 1 and 2. The program computes the three
shadows and checks their sizes 4, 6 and 9. The floor and the walls are moved away from the cells.
"""

import itertools

from mhb.figlib import FULL, figure

CELLS = {(x, y, z) for (x, y) in ((0, 0), (0, 1), (0, 2), (1, 0)) for z in range(3)}
FLOOR = {(x, y) for x, y, z in CELLS}
WALL_X = {(x, z) for x, y, z in CELLS}
WALL_Y = {(y, z) for x, y, z in CELLS}
assert (len(CELLS), len(FLOOR), len(WALL_X), len(WALL_Y)) == (12, 4, 6, 9)
assert len(CELLS) ** 2 <= len(FLOOR) * len(WALL_X) * len(WALL_Y)

ALT = ("Twelve unit cells in space: four stacks of height three, three of them in a row and one in front. Below them "
       "lies a flat shadow of four cells, in the form of an L. On one wall there is a shadow of two by three cells, "
       "and on the other wall a shadow of three by three cells.")

DX, DY, F = 4.6, 3.2, 1.9


@figure("p5-shea-shadows", size=(0.72 * FULL, 3.0), view=(38, 24), alt=ALT)
def shadows(c):
    square = ((0, 0), (1, 0), (1, 1), (0, 1))
    for x, y in FLOOR:
        c.polygon3([(x + s, y + t, -F) for s, t in square], fill="accent", k=0.6, opacity=1, edge="ink", width=0.5)
    for x, z in WALL_X:
        c.polygon3([(x + s, -DY, z + t) for s, t in square], fill="accent", k=0.6, opacity=1, edge="ink", width=0.5)
    for y, z in WALL_Y:
        c.polygon3([(-DX, y + s, z + t) for s, t in square], fill="accent", k=0.6, opacity=1, edge="ink", width=0.5)
    for (x, y, z), axis in itertools.product(sorted(CELLS), range(3)):
        step = [0, 0, 0]
        step[axis] = 1
        if (x + step[0], y + step[1], z + step[2]) in CELLS:
            continue
        face = {0: [(x + 1, y + s, z + t) for s, t in square], 1: [(x + s, y + 1, z + t) for s, t in square],
                2: [(x + s, y + t, z + 1) for s, t in square]}[axis]
        c.polygon3(face, fill="ink", k=(0.8, 0.7, 0.92)[axis], opacity=1, edge="ink", width=0.7)
    c.label((1, 1.6, -F), "A_{12}", pos="below", gap=8)
    c.label((1, -DY, 3), "A_{13}", pos="above", gap=6)
    c.label((-DX, 1.5, 3), "A_{23}", pos="above", gap=6)
