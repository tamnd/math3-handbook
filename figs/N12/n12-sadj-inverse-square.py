"""N12, Chapter 2, fig:sadj-inverse-square. The exponents a_+- = 1/2 +- sqrt(1/4 + c) of x^a for -u'' + c u / x^2 = 0.

x^a solves the equation exactly when a(a - 1) = c, and x^a is in L^2(0, 1) exactly when a > -1/2. The program
checks the equation for a_+- at a few c, that a_- = -1/2 exactly at c = 3/4, and the exponents at c = 0, 3/4, 2.
"""

import math

from mhb.figlib import figure


def ap(c):
    return 0.5 + math.sqrt(0.25 + c)


def am(c):
    return 0.5 - math.sqrt(0.25 + c)


for c in (-0.25, 0.0, 0.3, 0.75, 2.0, 3.0):
    for a in (ap(c), am(c)):
        assert abs(a * (a - 1) - c) < 1e-12
assert abs(am(0.75) + 0.5) < 1e-12 and am(0.7) > -0.5 > am(0.8)
assert (am(0), ap(0)) == (0.0, 1.0) and (am(2), ap(2)) == (-1.0, 2.0) and ap(0.75) == 1.5
# the integral of x^{2a} over (0, 1) is 1/(2a + 1) for a > -1/2: a Riemann sum for a = -1/4
N = 200000
assert abs(sum(((k + 0.5) / N) ** (-0.5) for k in range(N)) / N - 2) < 0.01

C0, C1, A0, A1 = -0.25, 3.0, -1.5, 2.5
ALT = ("Two branches of one curve against c from -1/4 to 3: the upper exponent a_+ rising from 1/2 to 2.3 and the "
       "lower exponent a_- falling from 1/2 to -1.3; they meet at c = -1/4. The region above the dashed line "
       "a = -1/2 is shaded: there x^a is square integrable near 0. The lower branch crosses the dashed line at "
       "c = 3/4. Dots mark both exponents at c = 0, 3/4 and 2.")


@figure("n12-sadj-inverse-square", size=(3.8, 2.5), aspect="auto", alt=ALT)
def inverse_square(c):
    c.view(C0 - 0.4, C1 + 0.3, A0 - 0.25, A1 + 0.25)
    c.region([(C0, -0.5), (C1, -0.5), (C1, A1), (C0, A1)])
    c.axes(C0, C1, A0, A1, xlabel="c", ylabel="a", xticks=[0.75, 2, 3], xticklabels=["", "2", "3"],
           yticks=[-1, -0.5, 1, 2], yticklabels=["-1", "", "1", "2"], over=0.15)
    c.helper((C0, -0.5), (C1, -0.5))
    c.label((C0, -0.5), r"-\tfrac{1}{2}", pos="left", gap=2)
    c.label((0.75, 0), r"\tfrac{3}{4}", pos="above", gap=2)
    c.function(ap, C0, C1, n=400)
    c.function(am, C0, C1, n=400)
    for x in (0.0, 0.75, 2.0):
        c.point((x, ap(x)), color="accent", r=1.6)
        c.point((x, am(x)), color="accent", r=1.6)
    c.label((2.6, ap(2.6)), r"a_+", pos="above left", size="footnotesize", color="accent", gap=2)
    c.label((2.6, am(2.6)), r"a_-", pos="below left", size="footnotesize", color="accent", gap=2)
