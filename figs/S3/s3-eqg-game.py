"""S3, Chapter 1, fig:eqg-game. The game Plates and cakes: (a) the two dice show 5 (plates) and 2 (cakes on each plate); (b) the 5 plates with 2 counters each, and 5 x 2 = 10 under them.

Method: die() of the school kit for the dice, with the words "plates" and "cakes" under them; group() of the kit for the plates. The code checks the counters against the product.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import die, kid

from s3kit import check, group

PLATES, EACH = 5, 2


ALT = ("(a) roll: two dice, one showing 5 dots with the word plates under it, and one showing 2 dots with the word "
       "cakes under it. (b) plates and cakes: 5 plates in a row with 2 cakes on each, and 5 times 2 equals 10 under "
       "them.")


@figure("s3-eqg-game", size=(FULL, 1.7), panels=2, ratios=(0.75, 1.6), alt=ALT)
def game(a, b):
    kid(a)
    kid(b)
    die(a, PLATES, at=(0.0, 0.0), size=1.1)
    die(a, EACH, at=(1.5, 0.0), size=1.1)
    a.text((0.0, -0.9), "plates")
    a.text((1.5, -0.9), "cakes")
    a.caption = "roll"
    for k in range(PLATES):
        group(b, (k * 1.15, 0.0), EACH, r=0.5)
    b.label((1.15 * (PLATES - 1) / 2, -0.95), r"5 \times 2 = 10")
    check("cakes", PLATES * EACH, 10)
    b.caption = "plates and cakes"
