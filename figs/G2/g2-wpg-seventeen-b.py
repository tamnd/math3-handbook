"""G2, Chapter 4, fig:wpg-seventeen-b. The eight wallpaper groups with a rotation of order 3, 4 or 6.

Each panel is the orbit of one flag under a group, built from the generators of the group by wpgkit. The program
checks the order of the point group, whether the group has mirrors, the largest order of a rotation, and whether
each centre of a rotation of that order lies on a mirror, against the list in Section 4.5.
"""

import numpy as np

from mhb.figlib import FULL, figure
from wpgkit import cell, draw_copies, motif_for, order, wallpaper

NAMES = ["p4", "p4m", "p4g", "p3", "p3m1", "p31m", "p6", "p6m"]
# (order of the point group, mirrors, largest rotation, each centre of that order on a mirror)
FACTS = {"p4": (4, False, 4, False), "p4m": (8, True, 4, True), "p4g": (8, True, 4, False),
         "p3": (3, False, 3, False), "p3m1": (6, True, 3, True), "p31m": (6, True, 3, False),
         "p6": (6, False, 6, False), "p6m": (12, True, 6, True)}
WINDOW = (0.0, 2.0, 0.0, 1.75)


def facts(g):
    mirrors, _ = g.axes()
    n = max(order(A) for A, _ in g.reps if np.linalg.det(A) > 0)
    top = [np.array(p) for p, k in g.centres().items() if k == n]
    on = all(g.has_mirror_through(p) for p in top)
    return len(g.reps), bool(mirrors), n, on


for name in NAMES:
    assert facts(wallpaper(name)) == FACTS[name], (name, facts(wallpaper(name)))

ALT = ("Eight small wallpaper patterns in two rows of four, each made of copies of one small flag. Copies turned over "
       "by a reflection are grey, the others are coloured. A dashed parallelogram marks one cell of the lattice. The "
       "first row is p4, p4m, p4g and p3, on a square or a hexagonal lattice; the second row is p3m1, p31m, p6 and "
       "p6m.")


@figure("g2-wpg-seventeen-b", size=(FULL, 3.0), panels=8, cols=4, alt=ALT)
def seventeen_b(*cs):
    for c, name in zip(cs, NAMES):
        g = wallpaper(name)
        motif, _ = motif_for(g)
        c.view(*WINDOW)
        draw_copies(c, g.copies(motif, WINDOW))
        c.polygon(cell(g), color="muted", width=0.6, dash="dashed")
        c.caption = name
