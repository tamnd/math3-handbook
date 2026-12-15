"""S10, Chapter 8, fig:gcl-squares. Euclid's method on an 18 x 12 rectangle: cut off the largest square, 12 x 12;
the rest is 6 x 12, which splits into two squares 6 x 6. The last square has side gcd(18, 12) = 6."""

from math import gcd

from mhb.figlib import FULL, figure, tint
from s10kit_gcl import grid, rect

W, H, U = 18, 12, 0.17


def euclid_squares(w, h):
    """The squares that Euclid's method cuts off a w x h rectangle, as (x, y, side) in units."""
    out, x, y = [], 0, 0
    while w and h:
        if w >= h:
            out.append((x, y, h))
            x, w = x + h, w - h
        else:
            out.append((x, y, w))
            y, h = y + w, h - w
    return out


@figure("s10-gcl-squares", size=(FULL, 2.4), alt="A rectangle of 18 by 12 small squares. A square of side 12 is cut off on the left. The strip of 6 by 12 that is left splits into two squares of side 6, one above the other. The squares are shaded in turn and marked 12, 6 and 6.")
def squares(c):
    sq = euclid_squares(W, H)
    assert [s for _, _, s in sq] == [12, 6, 6] and sq[-1][2] == gcd(W, H)
    grid(c, W, H, U)
    for k, (x, y, s) in enumerate(sq):
        rect(c, x * U, y * U, s * U, s * U, fill=tint("accent", 0.7 + 0.1 * k), color="accent", width=1.0)
        c.label(((x + s / 2) * U, (y + s / 2) * U), str(s), pos="center", size="small")
    c.label((W * U / 2, 0), "18", pos="below", size="small")
    c.label((0, H * U / 2), "12", pos="left", size="small")
