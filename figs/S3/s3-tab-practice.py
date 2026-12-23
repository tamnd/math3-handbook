"""S3, Chapter 3, fig:tab-practice. Four pictures for the first exercise: (a) 4 pairs of socks; (b) 6 rods of ten; (c) 3 hands of 5 fingers; (d) 7 coins of 5.

Method: a sock is a polygon with a foot turned to the right; a hand is a palm (a rounded rectangle) and five fingers (thin rounded rectangles, the thumb set lower); rod() and coin() of the kit. Two rows of two panels. The code checks 8, 60, 15 and 35.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import COIN_SIZE, FILL, LINE, check, coin, rod


def sock(c, x, y):
    c.polygon([(x, y), (x + 0.3, y), (x + 0.3, y - 0.55), (x + 0.6, y - 0.55), (x + 0.6, y - 0.85),
               (x, y - 0.85)], color="ink", width=LINE, fill=FILL)
    c.segment((x, y - 0.12), (x + 0.3, y - 0.12), color="ink", width=0.4)


def hand(c, x, y):
    """A hand with the bottom middle of its palm at (x, y); gives back its number of fingers."""
    c.rounded_rect(x - 0.3, y, x + 0.3, y + 0.55, 0.1, color="ink", width=LINE, fill=FILL)
    n = 0
    for k, h in enumerate((0.45, 0.55, 0.5, 0.4)):
        fx = x - 0.27 + k * 0.155
        c.rounded_rect(fx, y + 0.5, fx + 0.12, y + 0.5 + h, 0.05, color="ink", width=LINE, fill=FILL)
        n += 1
    c.rounded_rect(x + 0.27, y + 0.15, x + 0.55, y + 0.3, 0.05, color="ink", width=LINE, fill=FILL)
    return n + 1


ALT = ("Four panels in two rows. (a) 4 pairs of socks in a row. (b) 6 upright rods of ten. (c) 3 hands, each with 5 "
       "fingers. (d) 7 coins of 5, in a row of 4 over a row of 3.")


@figure("s3-tab-practice", size=(FULL, 2.8), panels=4, cols=2, alt=ALT)
def practice(a, b, c, d):
    for p in (a, b, c, d):
        kid(p)
    for k in range(4):
        sock(a, k * 1.0, 0.0)
        sock(a, k * 1.0 + 0.15, -0.1)
    check("socks", 4 * 2, 8)
    for k in range(6):
        rod(b, k * 0.28, -1.6, u=0.16)
    check("rods", 6 * 10, 60)
    fingers = sum(hand(c, k * 1.1, -1.0) for k in range(3))
    check("fingers", fingers, 15)
    s = COIN_SIZE[5]
    for k in range(7):
        i, j = divmod(k, 4)
        coin(d, (j * (s + 0.1), -i * (s + 0.1)), 5)
    check("coins", 7 * 5, 35)
