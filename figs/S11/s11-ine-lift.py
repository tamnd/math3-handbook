"""S11, Chapter 10, fig:ine-lift. A lift takes at most 600 kg; a worker of 80 kg takes b boxes of 25 kg. The bound
(600 - 80) / 25 = 20.8 is the accent mark. Each whole number b from 0 to 24 is tested in 80 + 25b <= 600: closed
dots are answers, open dots are not. The program asserts that the test agrees with b <= 20.8."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402

LO, HI, U = 0, 24, 0.42
LIMIT, MAN, BOX = 600, 80, 25


ALT = ("A number line for b with a dot at each whole number from 0 to 24. An upright mark stands at 20.8. The dots "
       "from 0 to 20 on its left are closed, and the dots from 21 to 24 on its right are open.")


@figure("s11-ine-lift", alt=ALT)
def tikz(_canvas) -> str:
    bound = Fraction(LIMIT - MAN, BOX)
    assert float(bound) == 20.8
    out = numberline(LO, HI, 0, U, label_every=2)
    for b in range(LO, HI + 1):
        ok = MAN + BOX * b <= LIMIT
        assert ok == (b <= bound)
        out += dot(nl_x(b, LO, U), 0, ok, r=0.08)
    xb = nl_x(float(bound), LO, U)
    out += f"\\draw[accent, line width={CURVE}pt] ({xb:.3f},-0.25) -- ({xb:.3f},0.5);\n"
    out += text(xb, 0.8, "$20.8$", size="\\small")
    out += text(nl_x(HI, LO, U) + 0.55, 0, "$b$", anchor="west")
    return out
