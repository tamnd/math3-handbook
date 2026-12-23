"""S2, Chapter 1, fig:practice-blocks. Four groups of base ten blocks for an exercise: (a) 1 hundred, 3 tens, 2 ones; (b) 4 hundreds and 7 ones; (c) 2 hundreds and 5 tens; (d) 3 hundreds, 12 tens and 4 ones.

Method: blocks(), centred in the width of the widest group so that all panels have the same scale, for each group at the same unit; the code checks the values 132, 407, 250 and 424 that the solutions give.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import blocks, blocks_width, check

U = 0.085
GROUPS = ((1, 3, 2, 132), (4, 0, 7, 407), (2, 5, 0, 250), (3, 12, 4, 424))

WIDTH = max(blocks_width(h, t, o, u=U, gap=0.22) for h, t, o, _ in GROUPS)


ALT = ("Four groups of base ten blocks in two rows. (a) 1 flat, 3 rods and 2 small cubes. (b) 4 flats and 7 small "
       "cubes. (c) 2 flats and 5 rods. (d) 3 flats, 12 rods and 4 small cubes.")

@figure("s2-practice-blocks", size=(FULL, 2.2), panels=4, cols=2, alt=ALT)
def practice(a, b, c, d):
    for p, (h, t, o, v) in zip((a, b, c, d), GROUPS):
        kid(p)
        check(str(v), 100 * h + 10 * t + o, v)
        w = blocks_width(h, t, o, u=U, gap=0.22)
        blocks(p, h, t, o, at=((WIDTH - w) / 2, 0), u=U, gap=0.22)
        p.path([(0, 0), (WIDTH, 0)], color=None)
