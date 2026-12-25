"""P5, Chapter 4, fig:aepr-histogram. The law of the number of ones in 1000 tosses with the chance 0.1.

The program computes the binomial law, and checks the probability 0.898 of the band from 85 to 115 ones and the number
2^510.35 of its words with exact whole numbers.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

N = 1000
LAW = [float(Fraction(math.comb(N, k) * 9**(N - k), 10**N)) for k in range(N + 1)]
BAND = range(85, 116)
assert abs(sum(LAW) - 1) < 1e-12
assert abs(sum(LAW[k] for k in BAND) - 0.898) < 5e-4
assert abs(math.log2(sum(math.comb(N, k) for k in BAND)) - 510.35) < 5e-3
assert max(LAW) == LAW[100] and abs(LAW[100] - 0.042) < 5e-5


def steps(lo, hi):
    """The outline of the bars from lo to hi, one bar of width 1 for each number of ones."""
    return [(k + s, LAW[k]) for k in range(lo, hi + 1) for s in (-0.5, 0.5)]


ALT = ("A graph with the number of ones from 60 to 140 on the horizontal axis and the probability on the vertical one, "
       "with marks at 0.02 and 0.04. The law is a hill of steps with its top near 0.042 at 100 ones. The part from 85 "
       "to 115 ones is shaded, and a brace above it has the number 0.898. The hill is almost flat below 70 and above "
       "130 ones.")


@figure("p5-aepr-histogram", size=(FULL, 2.2), aspect="auto", alt=ALT)
def histogram(c):
    c.region([(84.5, 0), *steps(85, 115), (115.5, 0)], color="accent", k=0.75)
    c.axes(60, 140, 0, 0.05, xlabel="", ylabel="", xticks=[70, 85, 100, 115, 130], yticks=[0.02, 0.04],
           origin=(60, 0), over=0.002, zero="")
    c.curve(steps(61, 139), color="accent", width=0.9)
    c.brace((84.5, 0.0445), (115.5, 0.0445), "0.898")
