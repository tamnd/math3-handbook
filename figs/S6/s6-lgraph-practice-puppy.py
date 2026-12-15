"""S6, Chapter 11, fig:lgraph-practice-puppy. A picture for the exercises: the mass of a puppy at the end of each month
from month 2 to month 7: 1.5, 2.5, 4.5, 6, 7 and 7.5 kg. The scale goes from 0 to 8 kg with a line at each 0.5 kg
and a number at each whole kilogram.

Method: the masses are Fractions; frame() draws 16 steps of 0.5 with label_every=2. Asserts check the gains that the
solutions use (the largest gain is 2 kg, from month 3 to month 4) and that each mass lies on a line of the grid.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid  # noqa: E402
from s6_lgraph import frame, plot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

MONTHS = [2, 3, 4, 5, 6, 7]
KG = [F(v) for v in ("1.5", "2.5", "4.5", "6", "7", "7.5")]
GAIN = [KG[i + 1] - KG[i] for i in range(5)]
assert max(GAIN) == 2 and GAIN.index(max(GAIN)) == 1 and KG[-1] - KG[0] == 6
assert all((2 * v).denominator == 1 for v in KG)


@figure("s6-lgraph-practice-puppy", size=(WIDE, 2.9), alt="A line graph of the mass of a puppy from month 2 to month 7, with a scale from 0 to 8 kilograms and a line at each half kilogram.")
def puppy(c):
    kid(c, "normalsize")
    X, Y = frame(c, [str(m) for m in MONTHS], 0, 8, F(1, 2), label_every=2, w=5.4, h=2.6, xname="age in months",
                 yname="mass in kg")
    plot(c, X, Y, KG)
