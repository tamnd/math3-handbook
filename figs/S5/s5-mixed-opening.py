"""S5, Chapter 7, fig:mixed-opening. Two pizzas of the same size, each cut into 4 equal slices. All 4 slices of the
first pizza and 3 slices of the second are eaten (shaded): 7 quarters, which is 1 whole pizza and 3 quarters.

Method: the program counts the shaded slices, 4 + 3 = 7, and checks 7/4 = 1 + 3/4 with divmod.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, mixed, pie  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N, EATEN = 4, 7
q, r = divmod(EATEN, N)
assert (q, r) == (1, 3) and F(EATEN, N) == q + F(r, N)
R = 1.0


@figure("s5-mixed-opening", size=(FULL, 2.6), alt="Two pizzas of the same size, each cut into 4 equal slices. All 4 slices of the first pizza are shaded, and 3 slices of the second pizza are shaded: seven quarters, one whole pizza and three quarters.")
def opening(c):
    kid(c)
    pie(c, N, N, at=(0, 0), r=R)
    pie(c, N, r, at=(2.7, 0), r=R)
    c.label((0, -R - 0.15), "1", pos="below")
    c.label((2.7, -R - 0.15), fr(r, N), pos="below")
    c.label((4.4, 0), fr(EATEN, N) + "=" + mixed(F(EATEN, N)), pos="right", size="LARGE")
