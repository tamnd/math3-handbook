"""S2, Chapter 4, fig:carry-ten-steps. 47 + 26 with blocks: (a) all together, 6 rods and 13 ones, with a dashed ring round ten of the ones; (b) the ten ones are swapped for one rod (white): 7 rods and 3 ones, 73.

Method: blocks() at the same unit in both panels and over the same width; boxes() of s2break gives the places of the ones, and the ring goes round the first ten (two columns of five). The code checks that both panels are worth 73.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2break import boxes
from s2kit import blocks, blocks_width, check

U = 0.15
W = blocks_width(0, 7, 13, u=U)


ALT = ("(a) 6 tens, 13 ones: 6 rods and 13 small cubes, with a dashed line round 10 of the small cubes. (b) 7 tens, "
       "3 ones: 7 rods, the last one white, and 3 small cubes.")


@figure("s2-carry-ten-steps", size=(FULL, 1.75), panels=2, alt=ALT)
def steps(a, b):
    for p in (a, b):
        kid(p)
        p.path([(0, -0.1), (W, -0.1)], color=None)
    blocks(a, 0, 6, 13, u=U)
    check("(a)", 10 * 6 + 13, 73)
    ones = boxes(0, 6, 13, u=U)["ones"][:10]
    x0 = min(q[0] for q in ones) - 0.07
    y0 = min(q[1] for q in ones) - 0.07
    x1 = max(q[2] for q in ones) + 0.07
    y1 = max(q[3] for q in ones) + 0.07
    a.rounded_rect(x0, y0, x1, y1, 0.08, color="accent", width=1.0, dash="dashed")
    check("ringed", len(ones), 10)
    a.caption = "6 tens, 13 ones"
    blocks(b, 0, 7, 3, u=U, new=(0, 1, 0))
    check("(b)", 10 * 7 + 3, 73)
    b.caption = "7 tens, 3 ones"
