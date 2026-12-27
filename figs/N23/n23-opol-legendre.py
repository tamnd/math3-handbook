"""N23, Chapter 8, fig:opol-legendre. P_20(cos theta) and its asymptotic form.

The program checks the largest difference on [0.2, pi - 0.2] and that the form is larger than 1 near the ends.
"""

import math

from mhb.figlib import FULL, figure

N = 20


def legendre(n, x):
    a, b = 1.0, x
    for k in range(1, n):
        a, b = b, ((2 * k + 1) * x * b - k * a) / (k + 1)
    return b


def exact(t):
    return legendre(N, math.cos(t))


def form(t):
    return math.sqrt(2 / (math.pi * N * math.sin(t))) * math.cos((N + 0.5) * t - math.pi / 4)


assert abs(legendre(10, 0.5) + 0.188229) < 1e-6
assert max(abs(exact(k / 1000) - form(k / 1000)) for k in range(200, 2942)) < 0.03
assert form(0.02) > 1

# the first angle where the form is below 1
A = next(k / 10000 for k in range(1, 1000) if form(k / 10000) < 1.0)

ALT = ("Two curves over the interval from 0 to pi. The first starts with the value 1, oscillates about ten times with waves of "
       "a height near 0.18 in the middle, and ends with the value 1. The dashed curve lies on it, except close to the two "
       "ends, where it leaves the panel at the top.")


@figure("n23-opol-legendre", size=(FULL * 0.95, 2.2), aspect="auto", alt=ALT)
def legendre_form(c):
    c.axes(0, math.pi, -0.45, 1.0, xlabel="", ylabel="", xticks=[math.pi / 2, math.pi], xticklabels=[r"\pi/2", r"\pi"],
           yticks=[-0.4, 0.4, 1], over=0.09, zero="")
    c.label((math.pi + 0.09, 0), r"\theta", pos="right", gap=2)
    c.function(exact, 0, math.pi, n=500, color="series1", width=1.3)
    c.function(form, A, math.pi - A, n=500, color="series2", width=1.1, dash="dashed")
