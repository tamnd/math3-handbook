"""N5, Chapter 6, fig:res-half-circle.

For f(z) = 1/(1 + z^4), the bound pi R/(R^4 - 1) of prop:res-arc-estimate and the modulus of the integral of f over
the upper half circle S_R, for 1.5 <= R <= 6, on a logarithmic scale. At R = 2 the bound is 0.419 and the modulus is
0.081. Both fall like R^{-3}.

The method: the program computes the arc integral by the midpoint rule in the angle, checks the two values at R = 2,
checks that the integral stays below the bound, and checks the slope -3 of both curves near R = 6.
"""

import cmath
import math

from mhb.figlib import FULL, figure

def f(z):
    return 1 / (1 + z ** 4)


def arc(R, n=4000):
    s = 0
    for k in range(n):
        t = math.pi * (k + 0.5) / n
        z = R * cmath.exp(1j * t)
        s += f(z) * 1j * z
    return abs(s * math.pi / n)


def bound(R):
    return math.pi * R / (R ** 4 - 1)


assert abs(bound(2) - 0.419) < 5e-4 and abs(arc(2) - 0.081) < 5e-4
RS = [1.5 + 4.5 * k / 90 for k in range(91)]
for R in RS:
    assert arc(R) < bound(R)
for g in (bound, arc):
    slope = (math.log(g(6)) - math.log(g(5.5))) / (math.log(6) - math.log(5.5))
    assert abs(slope + 3) < 0.1

ALT = ("Two decreasing curves for R from 1.5 to 6 on a logarithmic vertical scale from 0.001 to 1: the upper curve is "
       "the bound pi R/(R^4 - 1), and the lower curve is the modulus of the integral over the half circle. Both have "
       "close to the same slope; at R = 2 they are 0.419 and 0.081.")


@figure("n5-res-half-circle", size=(FULL * 0.6, 2.0), aspect="auto", alt=ALT)
def half(c):
    c.view(1.0, 6.7, -3.85, 0.65)
    c.axes(1.2, 6.2, -3.5, 0.3, xlabel="R", ylabel="", xticks=[2, 3, 4, 5, 6], yticks=[-3, -2, -1, 0],
           yticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1"], origin=(1.2, -3.5), zero="")
    c.curve([(R, math.log10(bound(R))) for R in RS], color="series1")
    c.curve([(R, math.log10(arc(R))) for R in RS], color="series2")
    c.point((2, math.log10(bound(2))), color="series1")
    c.point((2, math.log10(arc(2))), color="series2")
    c.label((3.2, math.log10(bound(3.2))), r"\frac{\pi R}{R^4 - 1}", pos="above right", size="footnotesize",
            color="series1")
    c.label((2.6, math.log10(arc(2.6))), r"\Big| \int_{S_R} f \Big|", pos="below left", size="footnotesize",
            color="series2")
