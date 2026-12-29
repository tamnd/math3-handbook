"""D15, Chapter 2, fig:bins-birthday. The probability that k people with 365 equally likely birthdays include two
with the same birthday, for k = 1, ..., 60, and the curve 1 - exp(-k(k - 1)/730) of prop:birthday.

The program computes the probabilities exactly with fractions, checks 0.5073 at k = 23 and 0.4757 at k = 22, so 23
is the first k with a probability above 1/2, and checks that the dashed curve lies below the points for every k,
since the product of prop:birthday is at most the exponential.
"""

import math
from fractions import Fraction

from mhb.figlib import figure, style

K = 60
P = []
q = Fraction(1)
for k in range(1, K + 1):
    q *= Fraction(365 - (k - 1), 365)
    P.append(float(1 - q))
assert math.isclose(P[22], 0.5073, abs_tol=5e-5) and math.isclose(P[21], 0.4757, abs_tol=5e-5)
assert min(k for k in range(1, K + 1) if P[k - 1] > 0.5) == 23
LOW = [1 - math.exp(-k * (k - 1) / 730) for k in range(1, K + 1)]
assert all(LOW[i] <= P[i] + 1e-15 for i in range(K))
assert math.isclose(LOW[22], 0.5000, abs_tol=5e-4)

ALT = ("A plot of the probability of a shared birthday against the number of people, from 1 to 60. The points "
       "rise slowly, then steeply, and pass one half at 23 people, where a dashed horizontal line at one half and "
       "a dashed vertical line at 23 meet. Near 60 people the points are close to 1. A thin dashed curve lies just "
       "below the points all the way.")


@figure("d15-bins-birthday", size=(4.2, 2.6), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 62, 0, 1.05, xlabel="k", ylabel="", xticks=[10, 23, 30, 40, 50, 60], yticks=[0.5, 1],
           over=0.06, zero="0")
    c.segment((0, 0.5), (23, 0.5), color="muted", width=style.CTRL, dash="dashed")
    c.segment((23, 0), (23, P[22]), color="muted", width=style.CTRL, dash="dashed")
    c.curve([(k, LOW[k - 1]) for k in range(1, K + 1)], color="series2", width=style.CTRL, dash="dashed")
    c.scatter([(k, P[k - 1]) for k in range(1, K + 1)], color="series1", r=1.1)
    c.point((23, P[22]), r=2.0, color="ink")
    c.label((23, P[22]), r"0.5073", pos="above left", size="footnotesize", gap=3)
