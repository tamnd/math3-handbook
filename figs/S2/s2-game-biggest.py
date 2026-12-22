"""S2, Chapter 1, fig:game-biggest. The game Biggest number: three dice show 2, 5 and 4, and the player puts the digits in the boxes for the hundreds, the tens and the ones to make 542.

Method: die() of the school kit three times with the pips 2, 5 and 4; a board of three boxes with the names over them; the digits go in the boxes from the largest to the smallest, which the code checks is the largest number that the dice can make (it tries all 6 orders).
"""
from itertools import permutations

from mhb.figlib import WIDE, figure
from mhb.figlib.school import die, kid

from s2kit import NAMES, check, tint

ROLL = (2, 5, 4)


ALT = ("(a) Roll three dice: the dice show 2, 5 and 4. (b) Make the biggest number: three boxes headed hundreds, "
       "tens and ones hold the digits 5, 4 and 2.")


@figure("s2-game-biggest", size=(WIDE, 1.35), panels=2, ratios=(1, 1.2), alt=ALT)
def game(a, b):
    kid(a)
    kid(b)
    for k, n in enumerate(ROLL):
        die(a, n, at=(k * 1.5, 0.0), size=1.1)
    a.caption = "roll three dice"
    best = sorted(ROLL, reverse=True)
    check("largest", int("".join(map(str, best))), max(int("".join(map(str, p))) for p in permutations(ROLL)))
    w = 1.25
    for k in range(3):
        x = k * w
        b.polygon([(x, -0.6), (x + w, -0.6), (x + w, 0.6), (x, 0.6)], color="ink", width=0.8,
                  fill=tint("accent", 0.9))
        b.text((x + w / 2, 0.88), NAMES[k], size="normalsize")
        b.label((x + w / 2, 0.0), str(best[k]), pos="center", size="Large")
    b.caption = "make the biggest number"
