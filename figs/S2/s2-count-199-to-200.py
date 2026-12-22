"""S2, Chapter 2, fig:count-199-to-200. Why 200 comes after 199: (a) 1 flat, 9 rods and 9 cubes, and one more cube (white); (b) the ten cubes are now a rod (white): 1 flat and 10 rods; (c) the ten rods are now a flat (white): 2 flats.

Method: blocks() of the kit three times at one unit, centred in the width of the widest group so the panels have one scale; the code checks that each group is worth 200.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import blocks, blocks_width, check

U, G = 0.1, 0.2
STEPS = (((1, 9, 10), (0, 0, 1)), ((1, 10, 0), (0, 1, 0)), ((2, 0, 0), (1, 0, 0)))
WIDTH = max(blocks_width(*n, u=U, gap=G) for n, _ in STEPS)
CAPTIONS = ("199 and one more", "ten ones make a ten", "ten tens make a hundred")


ALT = ("Three groups of blocks side by side. (a) 199 and one more: 1 flat, 9 rods and 10 small cubes, the last cube "
       "white. (b) Ten ones make a ten: 1 flat and 10 rods, the last rod white. (c) Ten tens make a hundred: 2 "
       "flats, the second one white.")


@figure("s2-count-199-to-200", size=(FULL, 1.25), panels=3, alt=ALT)
def steps(a, b, c):
    for p, (n, new), cap in zip((a, b, c), STEPS, CAPTIONS):
        kid(p)
        check(cap, 100 * n[0] + 10 * n[1] + n[2], 200)
        w = blocks_width(*n, u=U, gap=G)
        blocks(p, *n, at=((WIDTH - w) / 2, 0), u=U, gap=G, new=new)
        p.path([(0, 0), (WIDTH, 0)], color=None)
        p.caption = cap
