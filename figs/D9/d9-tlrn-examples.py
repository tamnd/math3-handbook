"""D9, Chapter 5, fig:tlrn-examples. The low-degree algorithm on f = sgn(2x_1 + x_2 + ... + x_10) with 200 examples
(ex:tlrn-low-degree): the 11 estimates of hat f(S), |S| <= 1, as dots with bars of half length
gamma = sqrt((2/200) ln 40), and the exact coefficients as short lines.

The estimates are copied from the log of TestLowDegreeExample in examples/D9/learn (seed (2026, 5)); the Go test
draws the examples. The program computes the exact coefficients by a count over the 1024 points and checks: hat f({})
= 0, hat f({1}) = 63/128, hat f({i}) = 7/32 for i >= 2, gamma = 0.1921 to four digits, and every exact value lies
within its bar.
"""

from fractions import Fraction
from itertools import product
from math import log, sqrt

from mhb.figlib import figure, style

N = 10
PTS = list(product([1, -1], repeat=N))


def f(x):
    return 1 if 2 * x[0] + sum(x[1:]) > 0 else -1


EXACT = [Fraction(sum(f(x) for x in PTS), 2**N)] + [Fraction(sum(f(x) * x[i] for x in PTS), 2**N) for i in range(N)]
assert EXACT[0] == 0 and EXACT[1] == Fraction(63, 128) and all(e == Fraction(7, 32) for e in EXACT[2:])
EST = [0.070, 0.460, 0.120, 0.190, 0.210, 0.150, 0.180, 0.190, 0.270, 0.320, 0.310]
GAMMA = sqrt(2 / 200 * log(40))
assert round(GAMMA, 4) == 0.1921
assert all(abs(a - float(e)) < GAMMA for a, e in zip(EST, EXACT))

ALT = ("A plot with eleven columns, labeled with the empty set and the sets {1} to {10}. In each column a dot is the "
       "estimate and a vertical bar of length 0.38 goes through it. A short horizontal line in each column is the "
       "exact coefficient: 0 for the empty set, about 0.49 for {1}, and about 0.22 for the other nine sets. Every "
       "short line crosses its bar.")

LABELS = [r"$\emptyset$"] + [rf"$\{{{i}\}}$" for i in range(1, N + 1)]


@figure("d9-tlrn-examples", size=(3.7, 2.3), aspect="auto", alt=ALT)
def examples(c):
    c.axes(-0.6, 10.6, -0.25, 0.75, xlabel="", ylabel="", xticks=range(11), yticks=[0, 0.25, 0.5, 0.75],
           xticklabels=LABELS, origin=(-0.6, -0.25), over=0.08, zero="")
    c.segment((-0.6, 0), (10.6, 0), color="light", width=style.CTRL)
    for j, (a, e) in enumerate(zip(EST, EXACT)):
        c.segment((j, a - GAMMA), (j, a + GAMMA), color="accent", width=style.VECTOR)
        c.segment((j - 0.3, float(e)), (j + 0.3, float(e)), color="ink", width=1.4)
        c.point((j, a), color="accent", r=2.2)
