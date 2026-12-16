"""D2, Chapter 11, fig:acf-scale. The coefficients of (1 - z)^(-alpha) on logarithmic scales.

The method: the program computes the coefficients binom(n + alpha - 1, n) of (1 - z)^(-alpha) by the ratio
c_n = c_(n-1) (n + alpha - 1)/n, for alpha = -1/2, 1/2, 1, 2, 3 and n up to 1000, and plots log10 |c_n| against
log10 n at 25 values of n spread evenly on the logarithmic scale. The dashed lines are log10 of n^(alpha - 1)/|Gamma(alpha)|.
It checks that the coefficients for alpha = -1/2 are negative for n >= 1, and that each ratio |c_n|/(n^(alpha-1)/|Gamma(alpha)|)
is within 0.4 per cent of 1 at n = 1000.
"""

import math

from mhb.figlib import WIDE, figure, style

N = 1000
ALPHAS = [-0.5, 0.5, 1, 2, 3]
COEF = {}
for a in ALPHAS:
    c = [1.0]
    for n in range(1, N + 1):
        c.append(c[-1] * (n + a - 1) / n)
    COEF[a] = c
assert all(x < 0 for x in COEF[-0.5][1:])
for a in ALPHAS:
    assert abs(abs(COEF[a][N]) / (N ** (a - 1) / abs(math.gamma(a))) - 1) < 4e-3
NS = sorted({round(10 ** (3 * k / 24)) for k in range(25)})
COLS = {-0.5: "series5", 0.5: "series4", 1: "series3", 2: "series2", 3: "series1"}
NAMES = {-0.5: r"\alpha = -\tfrac12", 0.5: r"\alpha = \tfrac12", 1: r"\alpha = 1", 2: r"\alpha = 2", 3: r"\alpha = 3"}

ALT = ("A chart with log base 10 of n from 0 to 3 across and log base 10 of the absolute value of the coefficient "
       "up the side, from -6 to 6. Five series of points, each along a dashed straight line: slope 2 for alpha = 3, "
       "slope 1 for alpha = 2, a flat line at 0 for alpha = 1, slope -1/2 for alpha = 1/2 and slope -3/2 for "
       "alpha = -1/2. The points leave their lines only for the first few n.")


@figure("d2-acf-scale", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def scale(c):
    c.axes(0, 3.2, -6, 6, xlabel=r"\log_{10} n", ylabel=r"\log_{10}\lvert c_n\rvert", xticks=[0, 1, 2, 3],
           yticks=[-6, -3, 0, 3, 6], origin=(0, -6))
    for a in ALPHAS:
        g = abs(math.gamma(a))
        c.segment((0, -math.log10(g)), (3, (a - 1) * 3 - math.log10(g)), color=COLS[a], dash="dashed",
                  width=style.CTRL)
        for n in NS:
            c.point((math.log10(n), math.log10(abs(COEF[a][n]))), color=COLS[a], r=1.3)
        c.label((3, (a - 1) * 3 - math.log10(g)), NAMES[a], pos="right", size="footnotesize", color=COLS[a])
