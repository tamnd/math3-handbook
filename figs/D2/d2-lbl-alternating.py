"""D2, Chapter 8, fig:lbl-alternating. The 16 alternating permutations of [5].

The method: the program lists the permutations w of [5] with w1 < w2 > w3 < w4 > w5, checks that there are
E_5 = 16 of them, and that the largest entry 5 is at position 2 in 8 of them and at position 4 in the other 8. The
top row has those with 5 at position 2 (series1), the bottom row those with 5 at position 4 (series2), each in
increasing order.
"""

from itertools import permutations

from mhb.figlib import FULL, figure, style

ALTS = [w for w in permutations(range(1, 6)) if w[0] < w[1] > w[2] < w[3] > w[4]]
assert len(ALTS) == 16
ROWS = [[w for w in ALTS if w[1] == 5], [w for w in ALTS if w[3] == 5]]
assert [len(r) for r in ROWS] == [8, 8]

ALT = ("Sixteen small zigzag drawings in two rows of eight. Each joins the points (i, w_i) for i from 1 to 5 of an "
       "alternating permutation, going up, down, up, down, with the permutation written under it. The top row, in "
       "one colour, has the eight with 5 in position 2, from 15243 to 45231. The bottom row, in a second colour, has "
       "the eight with 5 in position 4, from 13254 to 34251.")

DX, DY = 0.26, 0.2
CELL = 1.62


@figure("d2-lbl-alternating", size=(FULL, 1.75), alt=ALT)
def alternating(c):
    for r, row in enumerate(ROWS):
        col = f"series{r + 1}"
        y0 = -r * 1.65
        for k, w in enumerate(row):
            x0 = k * CELL
            for j in range(1, 6):
                c.segment((x0 + DX, y0 + j * DY), (x0 + 5 * DX, y0 + j * DY), color="light", width=style.GRID)
            pts = [(x0 + (i + 1) * DX, y0 + w[i] * DY) for i in range(5)]
            c.polyline(pts, color=col, width=style.VECTOR)
            for p in pts:
                c.point(p, color=col, r=1.4)
            c.text((x0 + 3 * DX, y0 - 0.12), "".join(map(str, w)), size="scriptsize")
