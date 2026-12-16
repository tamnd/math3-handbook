"""P2, Chapter 4, fig:mle-information (03-mle-information.md). A sharp and a flat Bernoulli log-likelihood.

Two samples of n = 40 trials: 4 successes (p hat = 0.1) and 20 successes (p hat = 0.5). Each curve is l(p) - l(p hat);
the dashed parabolas have the curvature n/(p hat (1 - p hat)), the observed information, 444.4 and 160. The program
asserts the curvatures by finite differences and that the first curve is the sharper one.
"""

import math

from mhb.figlib import FULL, figure, style

N = 40
CASES = [(4, "series1", r"x = 4"), (20, "series2", r"x = 20")]


def rel(x):
    ph = x / N

    def f(p):
        return x * math.log(p / ph) + (N - x) * math.log((1 - p) / (1 - ph))
    return f


def curv(x):
    ph = x / N
    return N / (ph * (1 - ph))


h = 1e-5
for x, _, _ in CASES:
    ph, f = x / N, rel(x)
    d2 = (f(ph + h) - 2 * f(ph) + f(ph - h)) / (h * h)
    assert abs(-d2 - curv(x)) / curv(x) < 1e-4
assert abs(curv(4) - 444.444) < 1e-3 and abs(curv(20) - 160) < 1e-9
assert rel(4)(0.2) < rel(20)(0.6)   # a step of 0.1 costs more at p hat = 0.1

def cut(f, out, ph):
    """The point between out and the peak ph where f = -6, by bisection."""
    a, b = out, ph
    for _ in range(80):
        m = (a + b) / 2
        if f(m) < -6:
            a = m
        else:
            b = m
    return b


ALT = ("Two log-likelihood curves of p for 40 trials, each shifted so that its top is 0. The curve for 4 successes "
       "peaks at 0.1 and falls steeply. The curve for 20 successes peaks at 0.5 and falls slowly. Dashed parabolas "
       "with the curvatures 444 and 160 follow each curve near its top.")


@figure("p2-mle-information", size=(FULL, 2.0), aspect="auto", alt=ALT)
def information(a):
    a.axes(0, 0.8, -6, 0, xlabel="p", ylabel=r"\ell(p) - \ell(\hat p)", xticks=[0.1, 0.3, 0.5, 0.7],
           yticks=[-6, -4, -2], over=0.03, zero="0", origin=(0, 0))
    for x, col, lab in CASES:
        ph = x / N
        lo, hi = cut(rel(x), 1e-6, ph), cut(rel(x), 1 - 1e-6, ph)
        a.function(rel(x), lo, hi, n=400, color=col, width=style.CURVE)
        w = math.sqrt(12 / curv(x))
        a.function(lambda p, x=x, ph=ph: -curv(x) * (p - ph) ** 2 / 2, max(0.0, ph - w), min(0.8, ph + w),
                   color=col, width=style.CTRL, dash="dashed")
    a.label((0.14, -5.0), r"x = 4", pos="right", color="series1", size="scriptsize")
    a.label((0.62, -3.0), r"x = 20", pos="right", color="series2", size="scriptsize")
