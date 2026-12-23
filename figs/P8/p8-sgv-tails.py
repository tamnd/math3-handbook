"""P8, Chapter 1, fig:sgv-tails. Three tails P(|X| >= t) on a logarithmic scale, t from 0 to 6.

The Gaussian tail is erfc(t/sqrt 2). The exponential tail is exp(-t). For a Student variable with 3 degrees of freedom
P(|X| >= t) = 1 - (2/pi)(arctan(u) + u/(1 + u^2)) with u = t/sqrt 3. The dashed curve is 2 exp(-3 t^2/8), the bound of
the text for the Gaussian variable. The program checks the order of the tails and the bound.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def gauss(t):
    return math.erfc(t / math.sqrt(2))


def student(t):
    u = t / math.sqrt(3)
    return 1 - 2 / math.pi * (math.atan(u) + u / (1 + u * u))


def bound(t):
    return 2 * math.exp(-3 * t * t / 8)


# The formula for the Student tail against the integral of its density 2/(pi sqrt 3) (1 + x^2/3)^-2.
X = np.linspace(0, 4, 40001)
Y = 2 / (math.pi * math.sqrt(3)) * (1 + X * X / 3) ** -2
assert math.isclose(1 - 2 * float(((Y[1:] + Y[:-1]) / 2).sum() * (X[1] - X[0])), student(4), rel_tol=1e-6)
T = [i / 50 for i in range(301)]
assert all(gauss(t) <= bound(t) for t in T)
assert all(gauss(t) < math.exp(-t) < student(t) for t in T if t >= 2)
LO = -7
T0 = math.sqrt(8 * math.log(2) / 3)     # the bound is 1 there

ALT = ("Three falling curves on a logarithmic scale. The Gaussian tail bends down like a parabola and is the lowest. "
       "The exponential tail is a straight line. The Student tail bends up and is the highest on the right. A dashed "
       "parabola lies above the Gaussian tail.")


@figure("p8-sgv-tails", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def tails(c):
    c.axes(0, 6.3, LO, 0.5, xlabel="t", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[-6, -4, -2, 0],
           yticklabels=["10^{-6}", "10^{-4}", "0.01", "1"], origin=(0, LO), over=0.0, zero="")
    c.curve([(t, math.log10(gauss(t))) for t in T if gauss(t) > 10 ** LO], color="series1")
    c.curve([(t, math.log10(math.exp(-t))) for t in T], color="series2")
    c.curve([(t, math.log10(student(t))) for t in T], color="series3")
    c.curve([(T0 + (6 - T0) * i / 100, math.log10(bound(T0 + (6 - T0) * i / 100))) for i in range(101)],
            color="series1", width=0.8, dash="dashed")
    c.label((3.6, math.log10(gauss(3.6))), "Gaussian", pos="below left", math=False, size="footnotesize",
            color="series1")
    c.label((5.1, math.log10(bound(5.1))), r"2e^{-3t^2/8}", pos="above right", size="footnotesize", color="series1", gap=4)
    c.label((5.3, math.log10(math.exp(-5.3))), r"e^{-t}", pos="below", size="footnotesize", color="series2", gap=4)
    c.label((4.4, math.log10(student(4.4))), "Student", pos="above", math=False, size="footnotesize", color="series3",
            gap=4)
