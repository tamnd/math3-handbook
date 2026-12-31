"""F12, Chapter 5, fig:cnin-pi-values. The values of pi in Chapter 5, each at -log10 of its distance from pi: 3 (the
Nine Chapters, Mikami 1913, p. 11), 157/50 (Liu Hui, p. 49), 22/7 and 355/113 (Zu Chongzhi, p. 50), 62832/20000
(Aryabhata, Clark 1930, p. 28) and Zu's two limits 3.1415926 and 3.1415927 (p. 50). Each distance is computed in exact
fractions from an enclosure of pi to 30 decimals, and the program checks its sign."""
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

PI_LO = Fraction("3.141592653589793238462643383279")
PI_HI = PI_LO + Fraction(1, 10 ** 30)
assert abs(float(PI_LO) - math.pi) < 1e-15

VALUES = [
    ("3", Fraction(3)),
    ("157/50", Fraction(157, 50)),
    ("22/7", Fraction(22, 7)),
    ("62832/20000", Fraction(62832, 20000)),
    ("355/113", Fraction(355, 113)),
    ("3.1415926", Fraction("3.1415926")),
    ("3.1415927", Fraction("3.1415927")),
]
ROWS = []
for name, v in VALUES:
    above = v > PI_HI
    assert above or v < PI_LO
    d_lo = v - PI_HI if above else PI_LO - v
    d_hi = v - PI_LO if above else PI_HI - v
    x = -math.log10(float(d_lo))
    assert math.isclose(x, -math.log10(float(d_hi)), rel_tol=1e-12)
    ROWS.append((name, x, above))
X = {name: x for name, x, _ in ROWS}
assert [a for _, _, a in ROWS] == [False, False, True, True, True, False, True]
assert math.isclose(X["355/113"], -math.log10(2.6676e-7), abs_tol=1e-4)
assert math.isclose(X["22/7"], -math.log10(1.2645e-3), abs_tol=1e-4)
assert math.isclose(X["62832/20000"], -math.log10(7.3464e-6), abs_tol=1e-4)
assert X["3.1415926"] < X["3.1415927"]

ALT = ("A dot chart with one row for each of seven values of pi, from the top: 3, 157/50, 22/7, 62832/20000, 355/113, "
       "3.1415926 and 3.1415927. The horizontal axis is minus the base-10 logarithm of the distance from pi, from 0 to "
       "8, so a dot further right is a closer value. The dots are at about 0.85, 2.80, 2.90, 5.13, 6.57, 7.27 and "
       "7.33. Values above pi are filled dots, and values below pi are hollow dots.")


@figure("f12-cnin-pi-values", size=(4.25, 2.1), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 8.4, 0, len(ROWS) + 0.6, xlabel=r"-\log_{10}|v-\pi|", ylabel="", xticks=[0, 2, 4, 6, 8], yticks=())
    for i, (name, x, above) in enumerate(ROWS):
        y = len(ROWS) - i
        c.segment((0, y), (x, y), color="muted", width=style.CONSTR, dash="dotted")
        c.point((x, y), hollow=not above, color="accent")
        c.text((-0.15, y), name, pos="left", size="footnotesize")
