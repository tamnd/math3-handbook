"""S2, Chapter 5, fig:break-game. The game Break and take: (a) the player has 4 rods and 3 ones, 43, and the die shows 5; (b) the player breaks a rod into ten ones (white) and takes 5 ones away: 3 rods and 8 ones are left, 38.

Method: die() of the school kit with 5 pips; blocks() for (4, 3) and for (3, 13) with the last 10 ones new; boxes() and cross() of s2break cross out 5 ones. The code checks 43 - 5 = 38.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import die, kid

from s2break import boxes, cross
from s2kit import blocks, blocks_width, check

U = 0.15
ROLL = 5


ALT = ("(a) 4 rods and 3 small cubes, and a die showing 5 dots; the label says 43, and the die shows 5. (b) 3 rods "
       "and 13 small cubes, 10 of them white, with 5 small cubes crossed out; the label says break a ten, take 5.")


@figure("s2-break-game", size=(WIDE, 1.55), panels=2, ratios=(1.1, 1), alt=ALT)
def game(a, b):
    kid(a)
    kid(b)
    w = blocks(a, 0, 4, 3, u=U)
    die(a, ROLL, at=(w + 1.1, 0.75), size=1.0)
    a.caption = "43, and the die shows 5"
    blocks(b, 0, 3, 13, u=U, new=(0, 0, 10))
    bx = boxes(0, 3, 13, u=U)
    for box in bx["ones"][-ROLL:]:
        cross(b, box)
    check("left", 10 * 3 + 13 - ROLL, 43 - ROLL)
    b.path([(0, 0), (blocks_width(0, 4, 3, u=U) + 1.6, 0)], color=None)
    b.caption = "break a ten, take 5"
