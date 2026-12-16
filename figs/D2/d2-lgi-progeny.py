"""D2, Chapter 12, fig:lgi-progeny. The law of the total progeny for the critical Poisson offspring law.

The method: the program computes P(N = n) = n^(n-1) e^(-n)/n! (the Borel law with lambda = 1) for n = 1 to 200 with
logarithms (lgamma), and the form n^(-3/2)/sqrt(2 pi). It checks that the ratio of the two is 0.92 to two digits at
n = 1, that it increases with n, and that it exceeds 0.999 at n = 200. It plots log10 P(N = n) against log10 n as
points at n = 1, ..., 10 and at about 30 further values spaced evenly in log n, and the form as a dashed line.
"""

import math

from mhb.figlib import WIDE, figure, style


def logp(n):
    return (n - 1) * math.log(n) - n - math.lgamma(n + 1)


def logform(n):
    return -1.5 * math.log(n) - 0.5 * math.log(2 * math.pi)


RATIO = [math.exp(logp(n) - logform(n)) for n in range(1, 201)]
assert round(RATIO[0], 2) == 0.92 and all(a < b for a, b in zip(RATIO, RATIO[1:])) and RATIO[-1] > 0.999
NS = sorted(set(list(range(1, 11)) + [round(10 ** (1 + 1.3 * i / 30)) for i in range(31)]))
assert NS[-1] == 200
L10 = math.log(10)
ALT = ("A chart with log base 10 of n from 0 to 2.4 across and log base 10 of the probability from -4.5 to 0 up. Blue "
       "points fall from about -0.43 at n = 1 to about -3.85 at n = 200 along a nearly straight line of slope -3/2. A "
       "dashed orange line, the form n^(-3/2)/sqrt(2 pi), lies just above the first points and meets the points for large n.")


@figure("d2-lgi-progeny", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def progeny(c):
    c.axes(0, 2.45, -4.5, 0, xlabel=r"\log_{10} n", ylabel=r"\log_{10} \mathbb{P}(N = n)", xticks=[1, 2],
           yticks=[-4, -3, -2, -1], over=0.1)
    c.polyline([(x / 100, logform(10 ** (x / 100)) / L10) for x in range(0, 236)], color="series2",
               width=style.VECTOR, dash="dashed")
    for n in NS:
        c.point((math.log10(n), logp(n) / L10), r=1.3, color="series1")
