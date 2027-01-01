"""F12, Chapter 7, fig:rena-ferrari. The graph of x^4 + 6x^2 + 36 - 60x, the quartic of Colla's question that
Ferrari solves in Ars Magna (1545), chapter XXXIX. It crosses the axis at the two real roots 0.6443988642 and
3.0998744240. The program finds the roots by bisection and checks them against the factors
(x^2 - lambda x + 6 + y0 - mu)(x^2 + lambda x + 6 + y0 + mu) with lambda = sqrt(2 y0 + 6), mu = 30/lambda and y0 the
positive real root of the resolvent y^3 + 15y^2 + 36y = 450."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402


def f(x):
    return x ** 4 + 6 * x ** 2 + 36 - 60 * x


def bisect(g, a, b, n=200):
    assert g(a) * g(b) < 0
    for _ in range(n):
        m = (a + b) / 2
        if g(a) * g(m) <= 0:
            b = m
        else:
            a = m
    return (a + b) / 2


y0 = bisect(lambda y: y ** 3 + 15 * y ** 2 + 36 * y - 450, 0.0, 10.0)
assert abs(y0 - 4.009791228535) < 1e-11
lam = math.sqrt(2 * y0 + 6)
mu = 30 / lam
assert abs(lam - 3.7442732882) < 1e-9 and abs(mu - 8.0122356705) < 1e-9
for x in (-1.0, 0.5, 2.0, 3.3):
    assert math.isclose(f(x), (x * x - lam * x + 6 + y0 - mu) * (x * x + lam * x + 6 + y0 + mu), rel_tol=1e-9)
R1 = bisect(f, 0.0, 1.0)
R2 = bisect(f, 2.0, 4.0)
assert f"{R1:.10f}" == "0.6443988642" and f"{R2:.10f}" == "3.0998744240"
s = 6 + y0 - mu
assert math.isclose(R1 + R2, lam) and math.isclose(R1 * R2, s)
# The other factor has no real root.
assert lam ** 2 - 4 * (6 + y0 + mu) < 0
X0, X1 = -0.5, 3.6
assert f(X0) < 70 and f(X1) < 70 and min(f(X0 + i * (X1 - X0) / 400) for i in range(401)) > -46

ALT = ("The graph of x to the fourth plus 6 x squared plus 36 minus 60 x for x from -0.5 to 3.6. It starts high on "
       "the left, falls through the x axis near 0.644, reaches a lowest value near -44 at about x = 2, and rises "
       "through the x axis again near 3.100. Dots mark the two crossings.")


@figure("f12-rena-ferrari", size=(4.5, 2.6), aspect="auto", alt=ALT)
def draw(c):
    c.axes(X0, X1 + 0.1, -50, 70, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[-40, -20, 20, 40, 60])
    c.function(f, X0, X1, color="series1", width=style.CURVE)
    c.point((R1, 0.0), f"{R1:.4f}", pos="above right", size="footnotesize")
    c.point((R2, 0.0), f"{R2:.4f}", pos="above left", size="footnotesize")
    c.label((1.9, 55), "x^4 + 6x^2 + 36 - 60x", pos="center", size="footnotesize", color="series1")
