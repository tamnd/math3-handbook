"""S2, Chapter 4, fig:carry-hundred-steps. 254 + 172 with blocks: (a) all together, 3 flats, 12 rods and 6 ones, with a dashed ring round ten of the rods; (b) the ten rods are swapped for one flat (white): 4 flats, 2 rods and 6 ones, 426.

Method: blocks() at the same unit in both panels, centred in the width of the wider one; boxes() of s2break gives the places of the rods for the ring. The code checks that both panels are worth 426, and that 254 + 172 = 426.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2break import boxes
from s2kit import blocks, blocks_width, check

U = 0.1
G = 0.2
W = blocks_width(3, 12, 6, u=U, gap=G)


ALT = ("(a) 3 flats, 12 rods and 6 small cubes, with a dashed line round 10 of the rods. (b) 4 flats, the last one "
       "white, 2 rods and 6 small cubes.")


@figure("s2-carry-hundred-steps", size=(FULL, 2.6), panels=2, cols=1, alt=ALT)
def steps(a, b):
    kid(a)
    kid(b)
    check("sum", 254 + 172, 426)
    for p, (h, t, o) in ((a, (3, 12, 6)), (b, (4, 2, 6))):
        check(f"{h} {t} {o}", 100 * h + 10 * t + o, 426)
        w = blocks_width(h, t, o, u=U, gap=G)
        at = ((W - w) / 2, 0)
        blocks(p, h, t, o, at=at, u=U, gap=G, new=(1, 0, 0) if p is b else (0, 0, 0))
        p.path([(0, -0.08), (W, -0.08)], color=None)
        if p is a:
            rods = boxes(h, t, o, at=at, u=U, gap=G)["rods"][:10]
            check("ringed", len(rods), 10)
            a.rounded_rect(rods[0][0] - 0.07, -0.07, rods[-1][2] + 0.07, 10 * U + 0.07, 0.08, color="accent",
                           width=1.0, dash="dashed")
    a.caption = "3 hundreds, 12 tens, 6 ones"
    b.caption = "4 hundreds, 2 tens, 6 ones"
