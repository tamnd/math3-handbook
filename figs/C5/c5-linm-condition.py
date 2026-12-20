"""C5, Chapter 2, fig:linm-condition. The condition number of the polynomial design with the columns 1, x, ..., x^d
for the horsepower of the 392 cars, against the degree d from 1 to 10, on a scale of powers of ten. The raw powers
use an exact Gram matrix, since their condition number passes 1/u; the other series maps horsepower onto [-1, 1]
first. The program checks the values at degrees 1, 6 and 10 (322, 6.9e15, 7.0e26 raw; 2.77, 140, 4100 mapped), the
bounds 46^d and 2^(d-1) of prop:linm-vandermonde, and that the raw powers pass 1/u = 2^53 at degree 7, with u
the unit roundoff 2^-53."""

import numpy as np

from _linm import cars, cond_powers_exact, powers, to_unit
from mhb.figlib import WIDE, figure

MPG, W, HP, ORG, NAME = cars()
D = list(range(1, 11))
RAW = [cond_powers_exact(HP, d) for d in D]
UNIT = [np.linalg.cond(powers(to_unit(HP), d)) for d in D]
for d, kr, ku in zip(D, RAW, UNIT):
    assert kr >= 46.0 ** d and ku >= 2.0 ** (d - 1)
assert round(RAW[0]) == 322 and f"{RAW[5]:.1e}" == "6.9e+15" and f"{RAW[9]:.1e}" == "7.0e+26"
assert round(UNIT[0], 2) == 2.77 and round(UNIT[5]) == 140 and round(UNIT[9], -2) == 4100
assert RAW[5] < 2.0 ** 53 < RAW[6]
LOG_U = 53 * np.log10(2)

ALT = ("A plot of the base 10 logarithm of a condition number, from 0 to 28 up, against the degree from 1 to 10 "
       "across. The points of the raw powers of horsepower rise on a straight line from 322 at degree 1 to 7.0 "
       "times 10 to the 26 at degree 10, and cross a dashed line at 9.0 times 10 to the 15, the reciprocal of the "
       "unit roundoff, between degrees 6 and 7. The points of horsepower mapped onto the interval from -1 to 1 "
       "rise slowly from 2.77 to about 4100.")


@figure("c5-linm-condition", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def condition(c):
    c.axes(0, 10.8, 0, 28, xlabel=r"d", ylabel=r"\kappa_2",
           xticks=D, yticks=[5, 10, 15, 20, 25],
           yticklabels=[r"10^{5}", r"10^{10}", r"10^{15}", r"10^{20}", r"10^{25}"], zero="1", over=0.3)
    c.segment((0, LOG_U), (10.8, LOG_U), color="muted", width=0.5, dash="dashed")
    c.label((0.2, LOG_U), r"1/u = 2^{53}", pos="above right", color="muted", size="footnotesize")
    for ys, col, text, at in ((RAW, "series1", r"\text{raw powers}", 7),
                              (UNIT, "series2", r"\text{mapped onto } [-1, 1]", 7)):
        pts = [(d, np.log10(k)) for d, k in zip(D, ys)]
        c.polyline(pts, color=col)
        for p in pts:
            c.point(p, color=col, r=1.3)
        c.label((at, np.log10(ys[int(at) - 1])), text, pos="left" if col == "series1" else "above",
                color=col, size="footnotesize")
