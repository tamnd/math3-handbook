"""P6, Chapter 12, fig:fkac-arcsine. The arcsine density.

The density 1/(pi sqrt(a (1 - a))) of the arcsine law on (0, 1), cut at the height 4 near the ends, with its least
value 2/pi at a = 1/2. The mass (2/pi) arcsin sqrt(0.1) = 0.2048 on [0, 0.1] is shaded dark, and the mass 0.0638 on
[0.45, 0.55] is shaded light. The program checks the two masses.
"""

import math

from mhb.figlib import WIDE, figure

from _fkac import curve


def density(a):
    return 1 / (math.pi * math.sqrt(a * (1 - a)))


def cdf(a):
    return 2 / math.pi * math.asin(math.sqrt(a))


TOP = 4.0
CUT = (1 - math.sqrt(1 - 4 / (math.pi * TOP) ** 2)) / 2   # density(CUT) = TOP
LOW, MID = cdf(0.1), cdf(0.55) - cdf(0.45)

assert abs(LOW - 0.2048) < 5e-5 and abs(MID - 0.0638) < 5e-5
assert abs(density(CUT) - TOP) < 1e-9 and abs(density(0.5) - 2 / math.pi) < 1e-12

ALT = ("A U-shaped curve over the interval from 0 to 1, high near both ends and cut at the height 4 there, with its "
       "lowest point 2/pi, about 0.64, at the middle 1/2, which a dot marks. The region under the curve from 0 to "
       "0.1 is shaded dark and labelled 0.2048. The region under the curve from 0.45 to 0.55 is shaded light and "
       "labelled 0.0638.")


@figure("p6-fkac-arcsine", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def arcsine(c):
    c.axes(0, 1, 0, TOP, xlabel="a", ylabel="", xticks=[0.1, 0.45, 0.55, 1], yticks=[2 / math.pi, 2, 4],
           yticklabels=[r"2/\pi", "2", "4"], over=0.05, zero="0")
    left = [(0, 0), (0, TOP)] + curve(density, CUT, 0.1, 60) + [(0.1, 0)]
    c.region(left, color="series1", k=0.45)
    c.region([(0.45, 0)] + curve(density, 0.45, 0.55, 20) + [(0.55, 0)], color="series1", k=0.82)
    c.curve(curve(density, CUT, 1 - CUT, 400), color="series1", width=1.0)
    c.point((0.5, round(2 / math.pi, 4)), color="ink", r=1.4)
    c.label((0.1, 1.6), "0.2048", pos="right", size="footnotesize")
    c.label((0.5, 0.64), "0.0638", pos="above", size="footnotesize", gap=5)
