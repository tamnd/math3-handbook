"""S10, Chapter 8, fig:gcl-opening. A floor of 18 x 12 units covered with square tiles of side 6, the largest
square tile that fits both sides with no cutting, because gcd(18, 12) = 6."""

from math import gcd

from mhb.figlib import FULL, figure
from s10kit_gcl import grid, tiles

W, H, U = 18, 12, 0.16


@figure("s10-gcl-opening", size=(FULL, 2.4), alt="Two rectangles of 18 by 12 small squares. The left one is covered with 6 square tiles of side 6, in 3 columns and 2 rows. The right one tries tiles of side 4: they fit the side 12 but not the side 18, and a strip of width 2 is left over.")
def opening(c):
    s = gcd(W, H)
    assert s == 6
    grid(c, W, H, U)
    n = tiles(c, W, H, s, U)
    assert n == 6
    c.label((W * U / 2, 0), r"18", pos="below", size="small")
    c.label((0, H * U / 2), r"12", pos="left", size="small")
    x0 = W * U + 0.9
    grid(c, W, H, U, at=(x0, 0))
    fit = 16
    assert W % 4 != 0 and H % 4 == 0
    tiles(c, fit, H, 4, U, at=(x0, 0))
    c.polygon([(x0 + fit * U, 0), (x0 + W * U, 0), (x0 + W * U, H * U), (x0 + fit * U, H * U)], color="ink",
              width=0.8, dash="dashed")
    c.label((x0 + W * U / 2, 0), r"18", pos="below", size="small")
    c.text((x0 + (fit + 1) * U, H * U + 0.05), "left over", pos="above", size="footnotesize")
