"""S3, Chapter 2, fig:arr-game. One round of the game Array builder: (a) Lan rolls 3 and 4 and colours 3 rows of 4 squares; (b) Ben rolls 2 and 5 and colours 2 rows of 5 squares. The dice stand at the left of each array.

Method: die() of the school kit for the two rolls, one over the other; squares() of the kit for the array on a light grid of squared paper. The code checks the two products 12 and 10.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import die, kid

from s3kit import check, squares

U = 0.4
ROLLS = (("Lan", 3, 4), ("Ben", 2, 5))


ALT = ("Two panels, each with two dice, one over the other, at the left of a grid of 4 rows of 6 squares. (a) Lan's "
       "dice show 3 and 4; 3 rows of 4 squares are coloured at the top left. (b) Ben's dice show 2 and 5; 2 rows of "
       "5 squares are coloured at the top left.")


@figure("s3-arr-game", size=(FULL, 1.8), panels=2, alt=ALT)
def game(*panels):
    for p, (name, r, k) in zip(panels, ROLLS):
        kid(p)
        die(p, r, at=(0.0, 0.35), size=0.6)
        die(p, k, at=(0.0, -0.45), size=0.6)
        squares(p, 4, 6, at=(0.7, 0.8), u=U, fill="white", outline=0.3)
        w, h = squares(p, r, k, at=(0.7, 0.8), u=U)
        check(name, int(round(w / U)) * int(round(h / U)), r * k)
        p.caption = f"{name}: ${r} \\times {k} = {r * k}$"
