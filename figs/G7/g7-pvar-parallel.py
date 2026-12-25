"""G7, Chapter 2, fig:pvar-parallel. Two parallel lines in the plane z = 1 and the planes that join them to 0.

The lines are y = 0 and y = 1. The program finds the common line of the planes y = 0 and y = z with a cross product and
checks that it is the line through (1, 0, 0), which does not meet the plane z = 1.
"""

import numpy as np

from mhb.figlib import figure, style

N0, N1 = np.array([0, 1, 0]), np.array([0, 1, -1])      # the planes y = 0 and y - z = 0
for x in (-2, 0, 2):
    assert N0 @ (x, 0, 1) == 0 and N1 @ (x, 1, 1) == 0   # they hold the lines y = 0 and y = 1 of the plane z = 1
common = np.cross(N0, N1)
assert common[0] != 0 and common[1] == common[2] == 0

ALT = ("The plane z = 1 as a horizontal sheet with the parallel lines y = 0 and y = 1. A vertical plane joins the first "
       "line to the origin 0 below the sheet, and a sloping plane joins the second line to 0. The two planes meet in a "
       "dashed horizontal line through 0, parallel to the two lines.")
L, D = 2.0, 0.3


@figure("g7-pvar-parallel", size=(4.0, 2.4), view=(-68, 20), alt=ALT)
def parallel(cv):
    cv.polygon3([(-L, 0, -D), (L, 0, -D), (L, 0, 1), (-L, 0, 1)], fill="muted", k=0.75, opacity=0.7)
    cv.polygon3([(-L, -D, -D), (L, -D, -D), (L, 1, 1), (-L, 1, 1)], fill="muted", k=0.6, opacity=0.7)
    cv.polygon3([(-L, -0.9, 1), (L, -0.9, 1), (L, 1.7, 1), (-L, 1.7, 1)], fill="accent", k=0.85, opacity=0.55)
    for y in (0, 1):
        cv.segment3((-L, y, 1), (L, y, 1), color="accent", width=style.CURVE)
        cv.label((-L, y, 1), f"y = {y}", pos="left", gap=5)
    cv.path([(-L - 0.35, 0, 0), (L + 0.35, 0, 0)], color="ink", width=style.VECTOR, dash="dashed")
    cv.point((0, 0, 0), "0", pos="below right")
    cv.label((-L, 1.7, 1), "z = 1", pos="above", gap=3)
