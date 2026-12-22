"""S2, Chapter 1, fig:other-ways-246. The same 246 in three ways: (a) 2 hundreds, 4 tens and 6 ones; (b) 1 hundred, 14 tens and 6 ones, where one hundred was broken into ten tens (white); (c) 24 tens and 6 ones.

Method: blocks(), centred in the width of the widest group so that all panels have the same scale, three times at the same unit, with the counts (2, 4, 6), (1, 14, 6) and (0, 24, 6); in (b) the last 10 rods are the new ones (white). The code checks that each way is worth 246.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import blocks, blocks_width, check

U = 0.085
WAYS = ((2, 4, 6), (1, 14, 6), (0, 24, 6))

WIDTH = blocks_width(0, 24, 6, u=U, gap=0.22)


ALT = ("Three rows of blocks. (a) 2 hundreds, 4 tens, 6 ones: 2 flats, 4 rods and 6 small cubes. (b) 1 hundred, 14 "
       "tens, 6 ones: 1 flat, 14 rods, the last 10 of them white, and 6 small cubes. (c) 24 tens, 6 ones: 24 rods "
       "and 6 small cubes.")

@figure("s2-other-ways-246", size=(FULL, 3.4), panels=3, cols=1, alt=ALT)
def ways(a, b, c):
    for p, (h, t, o), new in zip((a, b, c), WAYS, ((0, 0, 0), (0, 10, 0), (0, 0, 0))):
        kid(p)
        check(f"{h} {t} {o}", 100 * h + 10 * t + o, 246)
        w = blocks_width(h, t, o, u=U, gap=0.22)
        blocks(p, h, t, o, at=((WIDTH - w) / 2, 0), u=U, gap=0.22, new=new)
        p.path([(0, 0), (WIDTH, 0)], color=None)
        p.caption = f"{h} hundreds, {t} tens, {o} ones" if h != 1 else f"1 hundred, {t} tens, {o} ones"
        if h == 0:
            p.caption = f"{t} tens, {o} ones"
