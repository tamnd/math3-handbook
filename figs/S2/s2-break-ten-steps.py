"""S2, Chapter 5, fig:break-ten-steps. 52 - 17 with blocks in three steps: (a) 52 is 5 rods and 2 ones, too few ones to take 7; (b) one rod is broken into ten ones (white): 4 rods and 12 ones; (c) 1 rod and 7 ones are crossed out, and 3 rods and 5 ones are left.

Method: blocks() at the same unit in each panel, with the counts (5, 2), (4, 12) and (4, 12); in (b) and (c) the last 10 ones are new (white); in (c) boxes() and cross() cross out 1 rod and 7 ones. The code checks that (a) and (b) are both 52 and that 35 are left.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2break import boxes, cross
from s2kit import blocks, blocks_width, check

U = 0.15
W = blocks_width(0, 5, 12, u=U)


ALT = ("Three groups of blocks side by side. (a) 52: 5 rods and 2 small cubes. (b) 4 tens, 12 ones: 4 rods and 12 "
       "small cubes, 10 of them white. (c) Take away 17: the same blocks with 1 rod and 7 small cubes crossed out.")


@figure("s2-break-ten-steps", size=(FULL, 1.6), panels=3, alt=ALT)
def steps(a, b, c):
    for p in (a, b, c):
        kid(p)
        p.path([(0, 0), (W, 0)], color=None)
    blocks(a, 0, 5, 2, u=U)
    check("(a)", 10 * 5 + 2, 52)
    a.caption = "52"
    blocks(b, 0, 4, 12, u=U, new=(0, 0, 10))
    check("(b)", 10 * 4 + 12, 52)
    b.caption = "4 tens, 12 ones"
    blocks(c, 0, 4, 12, u=U, new=(0, 0, 10))
    bx = boxes(0, 4, 12, u=U)
    for box in bx["rods"][-1:] + bx["ones"][-7:]:
        cross(c, box)
    check("left", 10 * (4 - 1) + (12 - 7), 35)
    c.caption = "take away 17"
