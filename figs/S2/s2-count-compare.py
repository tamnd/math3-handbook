"""S2, Chapter 2, fig:count-compare. (a) 389 in blocks: 3 flats, 8 rods and 9 cubes; (b) 412: 4 flats, 1 rod and 2 cubes.

Method: blocks() of the kit at one unit, centred in the width of the widest group; the code checks both values and that the number with more flats is the greater.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import blocks, blocks_width, check

U, G = 0.095, 0.2
NUMS = (389, 412)
DIG = [(n // 100, n // 10 % 10, n % 10) for n in NUMS]
WIDTH = max(blocks_width(*d, u=U, gap=G) for d in DIG)


ALT = ("Two groups of blocks side by side. (a) 389: 3 flats, 8 rods and 9 small cubes. (b) 412: 4 flats, 1 rod and "
       "2 small cubes.")


@figure("s2-count-compare", size=(FULL, 1.2), panels=2, alt=ALT)
def compare(a, b):
    check("more flats is greater", DIG[1][0] > DIG[0][0], NUMS[1] > NUMS[0])
    for p, n, d in zip((a, b), NUMS, DIG):
        kid(p)
        check(str(n), 100 * d[0] + 10 * d[1] + d[2], n)
        w = blocks_width(*d, u=U, gap=G)
        blocks(p, *d, at=((WIDTH - w) / 2, 0), u=U, gap=G)
        p.path([(0, 0), (WIDTH, 0)], color=None)
        p.caption = str(n)
