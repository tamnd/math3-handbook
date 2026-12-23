"""S2, Chapter 3, fig:head-470-50. 470 + 50: (a) 4 flats and 7 rods, and 5 new rods (white): 4 flats and 12 rods; (b) ten rods make a new flat (white): 5 flats and 2 rods, which is 520.

Method: blocks() of the kit at one unit, centred in the width of the widest group; the code checks that both groups are worth 520.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import blocks, blocks_width, check

U, G = 0.1, 0.22
GROUPS = (((4, 12, 0), (0, 5, 0)), ((5, 2, 0), (1, 0, 0)))
WIDTH = max(blocks_width(*n, u=U, gap=G) for n, _ in GROUPS)


ALT = ("(a) 4 hundreds and 12 tens: 4 flats and 12 rods, the last 5 rods white. (b) 5 hundreds and 2 tens: 5 flats, "
       "the last one white, and 2 rods.")


@figure("s2-head-470-50", size=(FULL, 1.25), panels=2, alt=ALT)
def tens(a, b):
    for p, (n, new), cap in zip((a, b), GROUPS, ("4 hundreds and 12 tens", "5 hundreds and 2 tens")):
        kid(p)
        check(cap, 100 * n[0] + 10 * n[1] + n[2], 520)
        w = blocks_width(*n, u=U, gap=G)
        blocks(p, *n, at=((WIDTH - w) / 2, 0), u=U, gap=G, new=new)
        p.path([(0, 0), (WIDTH, 0)], color=None)
        p.caption = cap
