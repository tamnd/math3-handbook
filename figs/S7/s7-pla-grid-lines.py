"""S7, Chapter 1, fig:pla-grid-lines. Six lines on square paper, named a to f, for the check of Section 4:
a and b go across (parallel); c goes up and crosses both at right angles; d and e both go 2 squares right for each
square up (parallel); f goes 1 square right for each 2 squares down, and crosses d at a right angle.

Method: each line is a pair of grid points; the asserts check the slopes: equal slopes give parallel lines, and two
slopes whose product is -1 give perpendicular lines (the reason waits for a later volume; here the grid shows it).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import grid, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

LINES = {"a": ((1, 5), (5, 5)), "b": ((1, 3), (5, 3)), "c": ((3, 1), (3, 6)),
         "d": ((6, 1), (10, 3)), "e": ((6, 4), (10, 6)), "f": ((7, 4), (9, 0))}


def run_rise(n):
    (x0, y0), (x1, y1) = LINES[n]
    return x1 - x0, y1 - y0


def parallel(m, n):
    (p, q), (r, s) = run_rise(m), run_rise(n)
    return p * s - q * r == 0


def perpendicular(m, n):
    (p, q), (r, s) = run_rise(m), run_rise(n)
    return p * r + q * s == 0


assert parallel("a", "b") and parallel("d", "e") and perpendicular("a", "c") and perpendicular("b", "c")
assert perpendicular("d", "f") and perpendicular("e", "f") and not parallel("a", "d") and not parallel("c", "f")
CROSS = (8, 2)                                 # f crosses d here: (8, 2) is on both
assert run_rise("d") == (4, 2) and (CROSS[0] - 6) * 2 == (CROSS[1] - 1) * 4 and (9 - 8) * 4 == (2 - 0) * 2


@figure("s7-pla-grid-lines", size=(FULL, 2.2), alt="Square paper with six lines a to f. Lines a and b go across. Line c goes straight up through both. Lines d and e slope up gently. Line f slopes down steeply and crosses d.")
def pla_grid_lines(c):
    kid(c, "normalsize")
    grid(c, 0, 0, 11, 6, width=0.35)
    for n, (p, q) in LINES.items():
        c.segment(p, q, color="accent", width=1.6)
        c.point(p, r=1.5)
        c.point(q, r=1.5)
    c.right_angle(CROSS, LINES["d"][1], LINES["f"][0], s=6)
    where = {"a": ((1, 5), "left"), "b": ((1, 3), "left"), "c": ((3, 6), "above"), "d": ((10, 3), "right"),
             "e": ((10, 6), "right"), "f": ((9, 0), "right")}
    for n, (p, pos) in where.items():
        c.label(p, n, pos=pos, math=True, gap=3)
