"""S2, Chapter 6, fig:col-zero-blocks. 403 with blocks, before 168 is taken away: (a) 4 flats, no rods and 3 ones; (b) one flat is broken into ten rods (white): 3 flats, 10 rods and 3 ones; (c) one rod is broken into ten ones (white): 3 flats, 9 rods and 13 ones.

Method: blocks() at the same unit in the three panels, stacked, each centred in the width of the widest. The code checks that each panel is worth 403.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import blocks, blocks_width, check

U = 0.1
G = 0.2
W = blocks_width(3, 10, 13, u=U, gap=G)


ALT = ("Three rows of blocks. (a) 403: 4 flats and 3 small cubes, no rods. (b) Break a hundred: 3 flats, 10 white "
       "rods and 3 small cubes. (c) Break a ten: 3 flats, 9 rods and 13 small cubes, 10 of them white.")


@figure("s2-col-zero-blocks", size=(FULL, 3.5), panels=3, cols=1, alt=ALT)
def zero_blocks(a, b, c):
    for p, (h, t, o), new, cap in ((a, (4, 0, 3), (0, 0, 0), "403"),
                                   (b, (3, 10, 3), (0, 10, 0), "break a hundred: 3 hundreds, 10 tens, 3 ones"),
                                   (c, (3, 9, 13), (0, 0, 10), "break a ten: 3 hundreds, 9 tens, 13 ones")):
        kid(p)
        check(cap, 100 * h + 10 * t + o, 403)
        w = blocks_width(h, t, o, u=U, gap=G)
        blocks(p, h, t, o, at=((W - w) / 2, 0), u=U, gap=G, new=new)
        p.path([(0, -0.05), (W, -0.05)], color=None)
        p.caption = cap
