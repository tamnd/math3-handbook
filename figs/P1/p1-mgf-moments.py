"""P1, Chapter 9, fig:gf-mgf-moments. The mgf of Exp(1) near 0 with its first Taylor polynomials.

The mgf 1/(1 - t) on [-0.9, 0.7], the tangent 1 + t at 0 and the parabola 1 + t + t^2. The program checks that the
slope at 0 is the mean 1 and that half the second derivative at 0 is E[X^2]/2 = 1, by finite differences, and that
the moments n!/lambda^n come from the series for n up to 4.
"""

import math

from mhb.figlib import WIDE, figure, style


def M(t):
    return 1 / (1 - t)


h = 1e-4
assert abs((M(h) - M(-h)) / (2 * h) - 1) < 1e-6
assert abs((M(h) - 2 * M(0) + M(-h)) / (h * h) - 2) < 1e-3
# E[X^n] for Exp(1) by numerical integration against the coefficient n! of t^n / n!
for n in range(5):
    dx = 1e-3
    mom = sum(((k + 0.5) * dx) ** n * math.exp(-(k + 0.5) * dx) * dx for k in range(60000))
    assert abs(mom - math.factorial(n)) < 1e-3 * math.factorial(n)

ALT = ("One panel. A curve that rises slowly on the left and steeply on the right, with a straight line touching "
       "it at the point (0, 1) and a parabola that hugs it more closely near that point.")


@figure("p1-mgf-moments", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def mgf_moments(c):
    c.axes(-1, 0.8, 0, 3.6, xlabel="t", ylabel="", xticks=[-0.5, 0.5], yticks=[2, 3], origin=(0, 0))
    c.function(lambda t: 1 + t, -0.95, 0.75, color="muted", width=style.VECTOR)
    c.function(lambda t: 1 + t + t * t, -0.95, 0.75, color="ink", width=style.VECTOR, dash="dashed")
    c.function(M, -0.95, 0.72, color="accent", width=style.CURVE)
    c.label((0.7, M(0.7)), r"1/(1 - t)", pos="left", size="scriptsize", color="accent")
    c.label((0.75, 1.75), r"1 + t", pos="right", size="scriptsize", color="muted")
    c.label((-0.8, 1 - 0.8 + 0.64), r"1 + t + t^2", pos="above right", size="scriptsize")
    c.point((0, 1), r=1.5)
