"""S2, Chapter 4, fig:carry-game. The game Roll and carry: (a) Lan has 3 rods and 8 ones, 38, and rolls a 5 and a 4; (b) she takes 9 ones (white): now there are 17 ones; (c) she swaps ten ones for a rod (white): 4 rods and 7 ones, 47.

Method: blocks() at the same unit in the three panels, each as wide as the widest; die() of the school kit for the two dice. The code checks 38 + 5 + 4 = 47 in each panel.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import die, kid

from s2kit import blocks, blocks_width, check

U = 0.13
W = blocks_width(0, 4, 17, u=U) + 0.2


ALT = ("Three groups of blocks. (a) 3 rods and 8 small cubes, and two dice showing 5 and 4. (b) 3 rods and 17 small "
       "cubes, 9 of them white. (c) 4 rods, the last one white, and 7 small cubes; the label says carry: 47.")


@figure("s2-carry-game", size=(FULL, 1.5), panels=3, alt=ALT)
def game(a, b, c):
    for p in (a, b, c):
        kid(p)
        p.path([(0, -0.05), (W, -0.05)], color=None)
    w = blocks_width(0, 3, 8, u=U)
    blocks(a, 0, 3, 8, u=U)
    die(a, 5, at=(w + 0.55, 1.0), size=0.55)
    die(a, 4, at=(w + 0.55, 0.3), size=0.55)
    check("(a)", 38, 10 * 3 + 8)
    a.caption = "38, then 5 and 4"
    blocks(b, 0, 3, 17, u=U, new=(0, 0, 9))
    check("(b)", 10 * 3 + 17, 38 + 5 + 4)
    b.caption = "3 tens, 17 ones"
    blocks(c, 0, 4, 7, u=U, new=(0, 1, 0))
    check("(c)", 10 * 4 + 7, 47)
    c.caption = "carry: 47"
