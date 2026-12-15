"""S6, Chapter 3, fig:rnd-order-line. A number line from 2 to 2.5 in hundredths, with a label at each tenth. Dots
mark the masses of the three pumpkins: 2.08 (Kim), 2.25 (Ben) and 2.3 (Lan). The dots go from left to right in the
order of the masses. Thin lines join each dot to its label.

Method: dnumline() with step 1/100, label_every=10 and long ticks at the tenths; the dots are at the Fractions of the
masses, and the program checks that their x grow with the masses.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, dnumline, dot, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

LO, HI = F(2), F(25, 10)
MASSES = [("Kim", F(208, 100)), ("Ben", F(225, 100)), ("Lan", F(23, 10))]
assert all(LO <= m <= HI for _, m in MASSES)
assert [m for _, m in MASSES] == sorted(m for _, m in MASSES)


@figure("s6-rnd-order-line", size=(WIDE, 1.9), alt="A number line from 2 to 2.5 in hundredths. Dots at 2.08 for Kim, 2.25 for Ben and 2.3 for Lan, in this order from left to right.")
def order_line(c):
    kid(c)
    X = dnumline(c, LO, HI, "0.01", unit=18.0, label_every=10, size="normalsize", small="normalsize",
                 major="0.1", over=0.3)
    xs = [X(m) for _, m in MASSES]
    assert xs == sorted(xs)
    shift = {"Kim": 0.0, "Ben": -0.55, "Lan": 0.55}
    for (name, m), x in zip(MASSES, xs):
        dot(c, x, 0.0)
        c.segment((x, 0.1), (x + shift[name], 0.33), color="accent", width=0.5)
        c.label((x + shift[name], 0.33), dec(m), pos="above", color="accent", size="normalsize")
        c.text((x + shift[name], 0.8), name, pos="above", size="normalsize")
