"""S2, Chapter 2, fig:count-ten-more. (a) 246 in blocks; (b) ten more: one more rod (white) gives 256; (c) a hundred more: one more flat (white) gives 346.

Method: blocks() of the kit at one unit, centred in the width of the widest group; the code checks the values 246, 256 and 346.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import blocks, blocks_width, check

U, G = 0.095, 0.2
GROUPS = (((2, 4, 6), (0, 0, 0), 246), ((2, 5, 6), (0, 1, 0), 256), ((3, 4, 6), (1, 0, 0), 346))
WIDTH = max(blocks_width(*n, u=U, gap=G) for n, _, _ in GROUPS)


ALT = ("Three groups of blocks side by side. (a) 246: 2 flats, 4 rods and 6 small cubes. (b) Ten more, 256: one "
       "more rod, white. (c) A hundred more, 346: one more flat, white, with the 4 rods and 6 small cubes.")


@figure("s2-count-ten-more", size=(FULL, 1.2), panels=3, alt=ALT)
def more(a, b, c):
    for p, (n, new, v), cap in zip((a, b, c), GROUPS, ("246", "ten more: 256", "a hundred more: 346")):
        kid(p)
        check(cap, 100 * n[0] + 10 * n[1] + n[2], v)
        w = blocks_width(*n, u=U, gap=G)
        blocks(p, *n, at=((WIDTH - w) / 2, 0), u=U, gap=G, new=new)
        p.path([(0, 0), (WIDTH, 0)], color=None)
        p.caption = cap
