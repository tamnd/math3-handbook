"""S2, Chapter 5, fig:break-enough. 58 - 23 with blocks: (a) 5 rods and 8 ones, of which 2 rods and 3 ones are crossed out; (b) the same subtraction written in columns, with the answer 35.

Method: blocks() for 58 and boxes() of s2break for the same layout; cross() on the last 2 rods and the last 3 ones. The code counts the blocks left (3 rods, 5 ones) and checks 35 = 58 - 23; (b) is columns() of the kit.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2break import boxes, cross
from s2kit import blocks, check, columns

U = 0.16


ALT = ("(a) Base ten blocks: 5 rods and 8 small cubes, with the last 2 rods and 3 of the small cubes crossed out; "
       "the label says take away 2 tens and 3 ones. (b) The subtraction in columns: 58 minus 23, with the answer 35 "
       "under the line.")


@figure("s2-break-enough", size=(FULL, 1.6), panels=2, ratios=(1.6, 0.55), alt=ALT)
def enough(a, b):
    kid(a)
    kid(b)
    blocks(a, 0, 5, 8, u=U)
    bx = boxes(0, 5, 8, u=U)
    for box in bx["rods"][-2:] + bx["ones"][-3:]:
        cross(a, box)
    check("left", 10 * (5 - 2) + (8 - 3), 58 - 23)
    a.caption = "take away 2 tens and 3 ones"
    columns(b, ["58", "23"], "-", str(58 - 23))
    b.caption = "in columns"
