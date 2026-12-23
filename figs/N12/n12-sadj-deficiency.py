"""N12, Chapter 2, fig:sadj-deficiency. The deficiency solutions of the momentum on the half-line.

-i u' = i u has the solution e^{-x} and -i u' = -i u has the solution e^{x}. The program checks both equations by a
difference quotient, and that the integral of e^{-2x} over [0, infinity) is 1/2 (a Riemann sum on [0, 40]), while
the integral of e^{2x} over [0, X] grows without bound.
"""

import math

from mhb.figlib import figure

for x in (0.0, 0.7, 2.0):
    d = 1e-6
    dm = (math.exp(-(x + d)) - math.exp(-(x - d))) / (2 * d)
    dp = (math.exp(x + d) - math.exp(x - d)) / (2 * d)
    assert abs(-1j * dm - 1j * math.exp(-x)) < 1e-8
    assert abs(-1j * dp + 1j * math.exp(x)) < 1e-6
N = 400000
s = 40 / N
assert abs(sum(math.exp(-2 * (k + 0.5) * s) for k in range(N)) * s - 0.5) < 1e-8
assert (math.exp(2 * 10) - 1) / 2 > 1e8

X1, Y1 = 3.0, 3.0
ALT = ("The graphs of e^{-x} and e^{x} for x from 0 to 3. Both start at 1. The curve e^{-x} decays towards 0, and the "
       "region under the faster curve e^{-2x}, of area 1/2, is shaded. The curve e^{x} rises and leaves the top of the "
       "picture near x = 1.1.")


@figure("n12-sadj-deficiency", size=(3.6, 2.2), aspect="auto", alt=ALT)
def deficiency(c):
    c.view(-0.35, X1 + 0.5, -0.4, Y1 + 0.45)
    c.axes(0, X1, 0, Y1, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[1, 2, 3], over=0.3)
    xs = [X1 * k / 200 for k in range(201)]
    c.region([(0, 0)] + [(x, math.exp(-2 * x)) for x in xs] + [(X1, 0)])
    c.function(lambda x: math.exp(-x), 0, X1)
    c.function(lambda x: math.exp(x), 0, math.log(Y1), color="ink")
    c.label((1.6, math.exp(-1.6)), r"e^{-x}", pos="above right", size="footnotesize", color="accent", gap=2)
    c.label((math.log(2.6), 2.6), r"e^{x}", pos="right", size="footnotesize", gap=3)
    c.label((0.55, 0.12), r"e^{-2x}", pos="center", size="scriptsize")
