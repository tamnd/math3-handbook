"""G2, Chapter 4, fig:wpg-seventeen-a. The nine wallpaper groups whose point group has rotations of order at most 2.

Each panel is the orbit of one flag under a group, built from the generators of the group by wpgkit. The program
checks the order of the point group, whether the group has mirrors, whether it has glide axes that are not mirrors,
and the largest order of a rotation, against the list in Section 4.5.
"""

from mhb.figlib import FULL, figure
from wpgkit import cell, draw_copies, motif_for, order, wallpaper

NAMES = ["p1", "p2", "pm", "pg", "cm", "pmm", "pmg", "pgg", "cmm"]
# (order of the point group, mirrors, glide axes off the mirrors, largest rotation)
FACTS = {"p1": (1, False, False, 1), "p2": (2, False, False, 2), "pm": (2, True, False, 1),
         "pg": (2, False, True, 1), "cm": (2, True, True, 1), "pmm": (4, True, False, 2),
         "pmg": (4, True, True, 2), "pgg": (4, False, True, 2), "cmm": (4, True, True, 2)}
WINDOW = (0.0, 2.0, 0.0, 1.5)


def facts(g):
    mirrors, glides = g.axes()
    return len(g.reps), bool(mirrors), bool(glides), max(order(A) for A, _ in g.reps if A[0, 0] * A[1, 1] -
                                                         A[0, 1] * A[1, 0] > 0)


for name in NAMES:
    assert facts(wallpaper(name)) == FACTS[name], (name, facts(wallpaper(name)))

ALT = ("Nine small wallpaper patterns in a three by three grid, each made of copies of one small flag. Copies turned "
       "over by a reflection are grey, the others are coloured. A dashed parallelogram marks one cell of the lattice "
       "in each pattern. The panels are p1, p2, pm, pg, cm, pmm, pmg, pgg and cmm.")


@figure("g2-wpg-seventeen-a", size=(FULL, 3.6), panels=9, cols=3, alt=ALT)
def seventeen_a(*cs):
    for c, name in zip(cs, NAMES):
        g = wallpaper(name)
        motif, _ = motif_for(g)
        c.view(*WINDOW)
        draw_copies(c, g.copies(motif, WINDOW))
        corners = cell(g)
        c.polygon(corners, color="muted", width=0.6, dash="dashed")
        c.caption = name
