"""P2, Chapter 3, fig:pest-opening (index.md). The mean squared errors of three estimators of a binomial p, n = 10.

For X binomial (n, p) and an estimator (X + a)/(n + b), the variance is n p (1 - p)/(n + b)^2 and the bias is
(a - b p)/(n + b), so the MSE is a quadratic in p. The three estimators are X/n (a = b = 0), Laplace's (X + 1)/(n + 2)
and (X + sqrt(n)/2)/(n + sqrt(n)), whose MSE is the constant 1/(4 (sqrt(n) + 1)^2). The program checks the formulas
against the exact sums over the binomial law at several p, the constant, and that each pair of curves crosses.
"""

import math

from mhb.figlib import FULL, figure, style

N = 10
R = math.sqrt(N)
EST = {"mle": (0.0, 0.0), "laplace": (1.0, 2.0), "minimax": (R / 2, R)}


def mse(p, a, b):
    return (N * p * (1 - p) + (a - b * p) ** 2) / (N + b) ** 2


def exact(p, a, b):
    return sum(math.comb(N, k) * p ** k * (1 - p) ** (N - k) * ((k + a) / (N + b) - p) ** 2 for k in range(N + 1))


for p in (0.0, 0.13, 0.5, 0.71, 1.0):
    for a, b in EST.values():
        assert abs(mse(p, a, b) - exact(p, a, b)) < 1e-12
C = 1 / (4 * (R + 1) ** 2)
assert all(abs(mse(p / 20, *EST["minimax"]) - C) < 1e-12 for p in range(21))
assert abs(C - 0.01443) < 1e-5
for u, v in (("mle", "laplace"), ("mle", "minimax"), ("laplace", "minimax")):
    d = [mse(p / 100, *EST[u]) - mse(p / 100, *EST[v]) for p in range(101)]
    assert min(d) < 0 < max(d)  # the curves cross

ALT = ("Three curves of the mean squared error against p from 0 to 1; the axis shows 100 times the error. The curve "
       "of X over n is an arch from 0 up to 0.025 at p one half. The curve of Laplace's estimator is a flatter arch, "
       "higher near the ends and lower in the middle. A horizontal line at about 0.0144 belongs to the third estimator. Each pair of curves crosses.")


@figure("p2-pest-opening", size=(FULL, 2.0), aspect="auto", alt=ALT)
def opening(a):
    # the vertical axis shows 100 times the MSE, so that both axes have units of the same size
    a.axes(0, 1, 0, 2.8, xlabel="p", ylabel=r"100\,\mathrm{MSE}", xticks=[0, 0.25, 0.5, 0.75, 1],
           yticks=[1, 2], over=0.05, zero="0")
    a.function(lambda p: 100 * mse(p, *EST["mle"]), 0, 1, color="accent")
    a.function(lambda p: 100 * mse(p, *EST["laplace"]), 0, 1, color="ink", width=style.VECTOR, dash="dashed")
    a.function(lambda p: 100 * mse(p, *EST["minimax"]), 0, 1, color="muted", width=style.VECTOR)
    a.label((0.5, 100 * mse(0.5, *EST["mle"])), r"X/n", pos="above", color="accent", size="scriptsize")
    a.label((1, 100 * mse(1, *EST["laplace"])), r"(X+1)/(n+2)", pos="right", size="scriptsize")
    a.label((0.5, 100 * C), r"(X+\sqrt{n}/2)/(n+\sqrt{n})", pos="below", color="muted", size="scriptsize")
