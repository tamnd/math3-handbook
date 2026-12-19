"""F5, Chapter 5, fig:lcalc-factorial. The cost of the factorial by recursion through Y.

The number of normal-order steps from fact c_n to c_{n!}, with fact = Y F and F as in eq:lcalc-fact, for n = 0..6,
on a logarithmic scale, with n! dashed for comparison. The program reduces fact c_n for n <= 5 (f5kit, after
examples/F5/lambda) and checks the values and the steps against L_FACT_STEPS, which TestFactorial of the Go package
pins for n <= 6; the reduction of fact c_6, 666 652 steps, takes too long for a figure and is checked in Go.
"""

import math
import sys

from f5kit import L_FACT_STEPS, l_app, l_int, l_normalize, l_numeral, l_std

from mhb.figlib import FULL, figure

sys.setrecursionlimit(100000)
FACT = l_std("fact")
for n in range(6):
    nf, k = l_normalize(l_app(FACT, l_numeral(n)))
    assert l_int(nf) == math.factorial(n) and k == L_FACT_STEPS[n], n
assert L_FACT_STEPS[6] == 666652

ALT = ("A plot with n from 0 to 6 across and a logarithmic scale from 1 to a million up. Seven dots for the steps of "
       "fact c_n rise almost on a straight line from 12 at n = 0 to 666 652 at n = 6. A dashed line for n factorial "
       "lies below them, from 1 to 720, and rises a little more slowly.")


@figure("f5-lcalc-factorial", size=(FULL, 2.4), alt=ALT)
def factorial(c):
    c.view(-0.9, 7.6, -0.7, 6.6)
    c.axes(0, 6.5, 0, 6.2, xlabel="n", ylabel="", xticks=range(7), yticks=range(7),
           yticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5", "10^6"], grid=True)
    ys = [math.log10(s) for s in L_FACT_STEPS]
    c.path(list(zip(range(7), ys)), color="accent", width=0.6)
    for n, y in enumerate(ys):
        c.point((n, y), color="accent", r=1.8)
    c.path([(n, math.log10(math.factorial(n))) for n in range(7)], color="muted", width=0.6, dash="dashed")
    c.text((6.05, ys[6]), "steps", pos="right", size="scriptsize", color="accent")
    c.label((6.05, math.log10(720)), "n!", pos="right", size="scriptsize", color="muted")
    c.label((6, ys[6]), "666\\,652", pos="above left", size="scriptsize", color="accent")
