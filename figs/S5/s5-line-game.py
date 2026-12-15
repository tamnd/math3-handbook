"""S5, Chapter 2, fig:line-game. The game "Where is it?": a line from 0 to 2 on the floor with only 0, 1 and 2 marked, a
card with 5/4, a guess (a ring) at 1.4 and the true point (a dot) at 5/4, with the gap between them.

Method: the true point is at 5/4; the program computes the gap to the guess, 1.4 - 1.25 = 0.15 of the unit.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, fr, kid, numline, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

U = 3.6
TRUE, GUESS = F(5, 4), F(7, 5)
assert GUESS - TRUE == F(3, 20)


@figure("s5-line-game", size=(FULL, 1.7), alt="A card with five quarters on it, and a number line from 0 to 2 with only 0, 1 and 2. A ring marks the guess a little to the right of a dot that marks five quarters.")
def game(c):
    kid(c)
    rect(c, -2.2, -0.6, -1.0, 0.9, fill="white", width=0.9)
    c.label((-1.6, 0.15), fr(TRUE), pos="center", size="LARGE")
    X = numline(c, 0, 2, 1, unit=U, below="none")
    dot(c, X(TRUE), 0.0)
    dot(c, X(GUESS), 0.0, hollow=True)
    c.text((X(GUESS) + 0.1, -0.35), "guess", pos="below")
    c.label((X(TRUE) - 0.1, -0.35), fr(TRUE), pos="below")
