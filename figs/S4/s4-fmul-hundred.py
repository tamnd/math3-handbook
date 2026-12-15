"""S4, Chapter 8, fig:s4-fmul-hundred. Two hundred squares. (a) The multiples of 2 are tinted: they make the columns
that end in 0, 2, 4, 6 and 8. (b) The multiples of 5 are tinted: they make the columns that end in 0 and 5. The
multiples of 10 are the last column in both.

Method: the tinted numbers are the multiples from the kit; the code checks that a number up to 100 is a multiple of
2 exactly when its last digit is 0, 2, 4, 6 or 8, and a multiple of 5 exactly when it is 0 or 5.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_fmul import multiples  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import hundred_square, kid  # noqa: E402

TWOS, FIVES = multiples(2, 100), multiples(5, 100)
assert all((n in TWOS) == (n % 10 in (0, 2, 4, 6, 8)) for n in range(1, 101))
assert all((n in FIVES) == (n % 10 in (0, 5)) for n in range(1, 101))
assert set(multiples(10, 100)) == set(TWOS) & set(FIVES)
CELL = 0.32


@figure("s4-fmul-hundred", size=(FULL, 3.5), panels=2, alt="Two hundred squares with the numbers 1 to 100. In the first, the multiples of 2 are tinted: every second column, the columns of 2, 4, 6, 8 and 10. In the second, the multiples of 5 are tinted: the columns of 5 and 10.")
def hundred(a, b):
    for p, marked, name in ((a, TWOS, "multiples of 2"), (b, FIVES, "multiples of 5")):
        kid(p)
        hundred_square(p, cell=CELL, marked=marked, size="scriptsize")
        p.caption = name
