"""S2, Chapter 4, fig:carry-place-by-place. 34 + 25 with blocks: (a) 34 is 3 rods and 4 ones; (b) 25 is 2 rods and 5 ones, white; (c) together they are 5 rods and 9 ones, 59, with the blocks of 25 white.

Method: blocks() at the same unit in the three panels, each panel as wide as the widest. The code checks the three numbers and that 3 + 2 = 5 tens and 4 + 5 = 9 ones.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import FILL, blocks, blocks_width, check

U = 0.15
W = blocks_width(0, 5, 9, u=U)


ALT = ("Three groups of blocks side by side. (a) 34: 3 rods and 4 small cubes. (b) 25: 2 rods and 5 small cubes, "
       "all white. (c) Together, 59: 5 rods and 9 small cubes, with the blocks of 25 white.")


@figure("s2-carry-place-by-place", size=(FULL, 1.6), panels=3, alt=ALT)
def place_by_place(a, b, c):
    for p, (t, o), new, cap in ((a, (3, 4), (0, 0, 0), "34"), (b, (2, 5), (0, 0, 0), "25"),
                                (c, (5, 9), (0, 2, 5), "together: 59")):
        kid(p)
        p.path([(0, 0), (W, 0)], color=None)
        w = blocks_width(0, t, o, u=U)
        blocks(p, 0, t, o, at=((W - w) / 2, 0), u=U, new=new, fill="white" if p is b else FILL)
        p.caption = cap
    check("tens", 3 + 2, 5)
    check("ones", 4 + 5, 9)
    check("sum", 34 + 25, 59)
