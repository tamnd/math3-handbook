"""N12, Chapter 2, fig:sadj-escape. Classical motion with energy 0 from x = 1.

With the Hamiltonian p^2 + q(x) and energy 0 the motion is x' = 2 sqrt(-q(x)). For q = -x^4 this is x' = 2 x^2,
solved by x(t) = 1/(1 - 2t), which reaches infinity at t = 1/2. For q = -x^2 it is x' = 2x, solved by e^{2t}. The
program checks both equations by a difference quotient and the escape time as the integral of dx/(2 x^2) over
[1, infinity), which is 1/2.
"""

import math

from mhb.figlib import figure


def quartic(t):
    return 1 / (1 - 2 * t)


def square(t):
    return math.exp(2 * t)


for t in (0.0, 0.2, 0.45):
    d = 1e-7
    assert abs((quartic(t + d) - quartic(t - d)) / (2 * d) - 2 * quartic(t) ** 2) < 1e-4 * quartic(t) ** 2
    assert abs((square(t + d) - square(t - d)) / (2 * d) - 2 * square(t)) < 1e-6
assert quartic(0) == 1 and square(0) == 1
# the time to go from 1 to X is (1 - 1/X)/2
for X in (2.0, 10.0, 1e6):
    assert abs((1 - 1 / X) / 2 - 0.5) <= 0.25 and abs(quartic((1 - 1 / X) / 2) - X) < 1e-6 * X

X1 = 8.0
TQ = (1 - 1 / X1) / 2
ALT = ("Two curves of position x against time t, both starting at x = 1. The curve 1/(1 - 2t) for the potential -x^4 "
       "shoots up along the dashed vertical line t = 1/2 and leaves the picture before it. The curve e^{2t} for the "
       "potential -x^2 rises more slowly and is about 7.4 at t = 1.")


@figure("n12-sadj-escape", size=(3.6, 2.3), aspect="auto", alt=ALT)
def escape(c):
    c.axes(0, 1, 0, X1 + 0.5, xlabel="t", ylabel="x", xticks=[0.5, 1], xticklabels=[r"\tfrac{1}{2}", "1"],
           yticks=[1, 4, 8], over=0.08)
    c.helper((0.5, 0), (0.5, X1))
    c.function(quartic, 0, TQ)
    c.function(square, 0, 1, color="ink")
    c.label((0.42, quartic(0.42)), r"\frac{1}{1 - 2t}", pos="left", size="scriptsize", color="accent", gap=3)
    c.label((0.85, square(0.85)), r"e^{2t}", pos="above left", size="footnotesize", gap=3)
