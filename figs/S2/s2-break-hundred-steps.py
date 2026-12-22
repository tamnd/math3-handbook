"""S2, Chapter 5, fig:break-hundred-steps. 325 - 172 with blocks: (a) 3 flats, 2 rods and 5 ones, too few tens to take 7 tens; (b) one flat is broken into ten rods (white): 2 flats, 12 rods and 5 ones, and 1 flat, 7 rods and 2 ones are crossed out. Left: 1 flat, 5 rods and 3 ones, 153.

Method: blocks() at the same unit in both panels, centred in the width of the wider one; in (b) the last 10 rods are new (white), and boxes() and cross() of s2break cross out 1 flat, 7 rods and 2 ones. The code checks that both panels are worth 325 and that 153 is left.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2break import boxes, cross
from s2kit import blocks, blocks_width, check

U = 0.1
G = 0.2
W = blocks_width(2, 12, 5, u=U, gap=G)


ALT = ("(a) 325 as 3 flats, 2 rods and 5 small cubes. (b) 2 flats, 12 rods, of which 10 are white, and 5 small "
       "cubes; 1 flat, 7 rods and 2 small cubes are crossed out, and the label says break a hundred, then take away "
       "172.")


@figure("s2-break-hundred-steps", size=(FULL, 2.6), panels=2, cols=1, alt=ALT)
def steps(a, b):
    kid(a)
    kid(b)
    for p, (h, t, o) in ((a, (3, 2, 5)), (b, (2, 12, 5))):
        check(f"{h} {t} {o}", 100 * h + 10 * t + o, 325)
        w = blocks_width(h, t, o, u=U, gap=G)
        at = ((W - w) / 2, 0)
        blocks(p, h, t, o, at=at, u=U, gap=G, new=(0, 10, 0) if p is b else (0, 0, 0))
        p.path([(0, 0), (W, 0)], color=None)
        if p is b:
            bx = boxes(h, t, o, at=at, u=U, gap=G)
            for box in bx["flats"][-1:] + bx["rods"][-7:] + bx["ones"][-2:]:
                cross(p, box)
            check("left", 100 * (2 - 1) + 10 * (12 - 7) + (5 - 2), 153)
    a.caption = "325"
    b.caption = "break a hundred, then take away 172"
