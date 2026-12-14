"""N1, Chapter 1, fig:reals-number-line. The integers and the rationals on one line, and the gap of the rationals at the square root of 2.

Rows from top: N (0 to 4), Z (-3 to 4), the rationals p/q with 1 <= q <= 8 in [-3, 4], and a zoom of [1.40, 1.43]
with the rationals p/q, q <= 60, that lie there. The hollow point marks sqrt 2, which no rational hits. The method:
the program builds the rationals as exact fractions, checks that none of them squares to 2, and checks that the zoom
holds rationals on both sides of sqrt 2 within 0.001 of it.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure, style

LO, HI = -3, 4
QS = sorted({Fraction(p, q) for q in range(1, 9) for p in range(LO * q, HI * q + 1)})
Z0, Z1 = Fraction(140, 100), Fraction(143, 100)
ZS = sorted({Fraction(p, q) for q in range(1, 61) for p in range(0, 2 * q) if Z0 <= Fraction(p, q) <= Z1})
assert all(x * x != 2 for x in QS + ZS)
R2 = math.sqrt(2)
assert any(R2 - 0.001 < float(x) < R2 for x in ZS) and any(R2 < float(x) < R2 + 0.001 for x in ZS)

ALT = ("Four number lines, one above the other. The top line has dots at 0, 1, 2, 3 and 4, the second line has "
       "dots at the integers from -3 to 4, and the third line has many dots at fractions with small denominators. "
       "The fourth line magnifies the part from 1.40 to 1.43 and shows more fractions there. An open circle on the "
       "third and fourth lines marks the square root of 2, which is not a fraction.")

ROWS = {"N": 2.4, "Z": 1.6, "Q": 0.8}
YZ = -0.4


def zx(x):
    """The place of x of the zoom row on the drawing."""
    return LO + float((Fraction(x) - Z0) / (Z1 - Z0)) * (HI - LO)


@figure("n1-number-line", size=(FULL, 2.2), alt=ALT)
def number_line(c):
    for name, y in ROWS.items():
        c.path([(LO - 0.4, y), (HI + 0.4, y)], color="ink", width=style.AXIS, arrow="<->")
        c.label((LO - 0.55, y), rf"\mathbb{{{name}}}", pos="left")
    for n in range(0, HI + 1):
        c.point((n, ROWS["N"]), r=1.7)
    for n in range(LO, HI + 1):
        c.point((n, ROWS["Z"]), r=1.7)
        c.label((n, ROWS["Q"]), str(n), pos="below", size="footnotesize", gap=3)
    for x in QS:
        r = 1.5 if x.denominator == 1 else (1.1 if x.denominator <= 2 else 0.7)
        c.point((float(x), ROWS["Q"]), r=r, color="ink" if x.denominator <= 2 else "muted")
    c.point((R2, ROWS["Q"]), r=2.3, hollow=True, color="accent")
    c.label((R2, ROWS["Q"]), r"\sqrt{2}", pos="above", color="accent", gap=4)
    # the zoom
    c.path([(LO - 0.4, YZ), (HI + 0.4, YZ)], color="ink", width=style.AXIS)
    c.helper((float(Z0), ROWS["Q"] - 0.05), (LO, YZ + 0.12))
    c.helper((float(Z1), ROWS["Q"] - 0.05), (HI, YZ + 0.12))
    for k in range(4):
        x = Fraction(140 + k, 100)
        c.tick((zx(x), YZ), (0, 1), length=4.0)
        c.label((zx(x), YZ), f"{float(x):.2f}", pos="below", size="footnotesize", gap=3)
    for x in ZS:
        c.point((zx(x), YZ), r=0.9, color="muted")
    c.point((zx(Fraction(R2)), YZ), r=2.3, hollow=True, color="accent")
    c.label((zx(Fraction(R2)), YZ), r"\sqrt{2}", pos="above", color="accent", gap=4)
