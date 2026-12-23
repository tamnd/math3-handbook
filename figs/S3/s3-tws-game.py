"""S3, Chapter 11, fig:tws-game. The board of the class shop: a pencil with a price tag of 4 and a rubber with a price tag of 3, and on the right the two dice that Lan rolls, 3 and 5.

Method: the pencil is a long polygon with a pointed tip and a band at its end, the rubber is a rounded rectangle in two parts, each tag is a small rounded rectangle with the price, and die() of the school kit draws the dice. The code checks the two costs that Lan can choose, 3 x 4 + 5 x 3 = 27 and 5 x 4 + 3 x 3 = 29.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import die, kid

from s3kit import FILL, LIGHT, LINE, THIN, check

PENCIL, RUBBER = 4, 3
ROLL = (3, 5)


def tag(c, x, y, price):
    c.rounded_rect(x - 0.3, y - 0.22, x + 0.3, y + 0.22, 0.08, color="ink", width=THIN, fill="white")
    c.label((x, y), str(price), pos="center", math=False)


ALT = ("From left to right: a pencil with a price tag of 4 over it and the word pencil under it; a rubber with a "
       "price tag of 3 and the word rubber; and two dice showing 3 and 5.")


@figure("s3-tws-game", size=(FULL, 1.4), alt=ALT)
def game(c):
    kid(c)
    check("costs", [ROLL[0] * PENCIL + ROLL[1] * RUBBER, ROLL[1] * PENCIL + ROLL[0] * RUBBER], [27, 29])
    # the pencil
    y = 0.0
    c.polygon([(0, y - 0.15), (2.0, y - 0.15), (2.0, y + 0.15), (0, y + 0.15)], color="ink", width=LINE, fill=FILL)
    c.polygon([(2.0, y - 0.15), (2.45, y), (2.0, y + 0.15)], color="ink", width=LINE, fill=LIGHT)
    c.polygon([(2.33, y - 0.04), (2.45, y), (2.33, y + 0.04)], color=None, fill="ink")
    c.polygon([(-0.3, y - 0.15), (0, y - 0.15), (0, y + 0.15), (-0.3, y + 0.15)], color="ink", width=LINE, fill=LIGHT)
    tag(c, 1.1, 0.6, PENCIL)
    c.text((1.1, -0.45), "pencil")
    # the rubber
    c.rounded_rect(3.3, -0.25, 4.5, 0.25, 0.08, color="ink", width=LINE, fill="white")
    c.rounded_rect(3.3, -0.25, 3.85, 0.25, 0.08, color="ink", width=LINE, fill=LIGHT)
    tag(c, 3.9, 0.6, RUBBER)
    c.text((3.9, -0.45), "rubber")
    # Lan's dice
    for k, n in enumerate(ROLL):
        die(c, n, at=(5.8 + k * 1.0, 0.1), size=0.75)
