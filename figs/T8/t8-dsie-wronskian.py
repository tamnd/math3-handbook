"""T8, Chapter 7, fig:dsie-wronskian. P(x, alpha) and P(x, 63/50) for P = 2x^3 + 2 - 3x^2 y near alpha = 2^(1/3).

The program checks the factorization P(x, alpha) = (x - alpha)^2 (2x + alpha) numerically, and with fractions that
5/4 is a zero of P(x, 63/50). It finds the other zero near alpha by bisection.
"""

from fractions import Fraction

from mhb.figlib import figure

A = 2 ** (1 / 3)
Y = Fraction(63, 50)


def P(x, y):
    return 2 * x**3 + 2 - 3 * x**2 * y


assert P(Fraction(5, 4), Y) == 0
assert all(abs(P(x, A) - (x - A) ** 2 * (2 * x + A)) < 1e-12 for x in (1.2, 1.25, 1.3))
lo, hi = 1.262, 1.275
assert P(lo, float(Y)) < 0 < P(hi, float(Y))
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if P(mid, float(Y)) < 0 else (lo, mid)
Z2 = lo
assert 1.26 < Z2 < 1.271
S = 1000  # the vertical unit is 1/1000

ALT = ("Two graphs over x from 1.24 to 1.28, with a vertical scale from -0.0005 to 0.0015. The dashed graph of P(x, "
       "alpha) touches the x axis at alpha = 1.2599 and stays above it. The solid graph of P(x, 63/50) lies a little "
       "lower and crosses the axis twice, at 5/4 and at about 1.2699.")


@figure("t8-dsie-wronskian", size=(4.4, 2.8), aspect="auto", alt=ALT)
def plot(c):
    c.view(1.2345, 1.2885, -0.75, 1.95)
    c.axes(1.238, 1.282, -0.55, 1.6, xlabel="x", ylabel="", xticks=[1.245, 1.275], yticks=[-0.5, 0.5, 1, 1.5],
           yticklabels=["-0.0005", "0.0005", "0.001", "0.0015"], origin=(1.238, 0), zero="", over=0.002)
    c.function(lambda x: S * P(x, A), 1.2385, 1.281, n=200, color="series1", dash="dashed")
    c.function(lambda x: S * P(x, float(Y)), 1.2385, 1.281, n=200, color="series2")
    c.point((A, 0), color="series1", r=1.8)
    c.point((1.25, 0), color="series2", r=1.8)
    c.point((Z2, 0), color="series2", r=1.8)
    c.label((A, 0), r"\alpha", pos="above", color="series1", size="footnotesize", gap=4)
    c.label((1.25, 0), "5/4", pos="above right", color="series2", size="footnotesize", gap=3)
