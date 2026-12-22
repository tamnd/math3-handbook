"""S2, Chapter 12, fig:pic-game. The game Roll and count: a die is rolled 20 times, and each roll is a tally mark in the row of its face: 1 three times, 2 four times, 3 twice, 4 five times, 5 three times, 6 three times.

Method: die() and tally() of the school kit, one row for each face. The code checks the 20 rolls.
"""
from mhb.figlib import HALF, figure
from mhb.figlib.school import die, kid, tally

from s2kit import check

ROLLS = (3, 4, 2, 5, 3, 3)


ALT = ("Six rows, one for each face of a die from 1 to 6, with tally marks on the right. Face 1 has 3 marks, face 2 "
       "has 4, face 3 has 2, face 4 has 4 marks crossed by a fifth, face 5 has 3 and face 6 has 3.")


@figure("s2-graph-game", size=(HALF, 3.0), alt=ALT)
def game(c):
    kid(c)
    check("rolls", sum(ROLLS), 20)
    for i, k in enumerate(ROLLS):
        y = -0.7 * i
        die(c, i + 1, at=(0.0, y), size=0.5)
        tally(c, k, at=(0.6, y - 0.2), h=0.4, gap=0.13, group=0.25, width=1.2)
