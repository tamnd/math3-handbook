"""S5, Chapter 2, fig:line-practice-missing. A number line from 0 to 2 in fifths. Some ticks have their fraction under
them, and four ticks have a box with a letter in place of the fraction: P at 2/5, Q at 5/5, R at 7/5 and S at 10/5.

Method: the ticks are at k/5 for k = 0 to 10; the program checks the hidden fractions against the solutions.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, numline, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

U = 3.6
N = 5
HIDDEN = {2: "P", 5: "Q", 7: "R", 10: "S"}
SHOWN = [0, 1, 3, 4, 6, 8, 9]
assert set(HIDDEN) | set(SHOWN) == set(range(2 * N + 1)) - set()
assert F(10, N) == 2 and F(5, N) == 1


@figure("s5-line-practice-missing", size=(FULL, 1.4), alt="A number line from 0 to 2 cut into fifths. Most ticks have their fraction under them; the ticks for P, Q, R and S have a box in place of the fraction.")
def missing(c):
    kid(c)
    X = numline(c, 0, 2, N, unit=U, below="none", above="none")
    for k in SHOWN:
        c.label((X(F(k, N)), -0.2), fr(k, N), pos="below", gap=1.0)
    for k, name in HIDDEN.items():
        x = X(F(k, N))
        rect(c, x - 0.22, -1.0, x + 0.22, -0.3, fill="white", width=0.7)
        c.label((x, -0.65), name, pos="center", size="normalsize")
