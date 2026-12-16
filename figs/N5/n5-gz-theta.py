"""N5, Chapter 12, fig:gz-theta.

The theta function theta(t) = sum over n in Z of e^{-pi n^2 t} for 0.2 <= t <= 3 (accent), the function theta(1/t)
(ink), and dots at the values sqrt(t) theta(t), which lie on the second curve. The two curves cross at t = 1, where
theta(1) = pi^{1/4}/Gamma(3/4) = 1.0864. As t grows, theta(t) tends to 1, and theta(1/t) grows like sqrt(t).

The method: the program sums the series for |n| <= 40, checks theta(1/t) = sqrt(t) theta(t) to 10^{-12} at every dot,
the value at t = 1, and that theta(3) - 1 is below 2 e^{-3 pi} (1 + 10^{-3}).
"""

import math

from mhb.figlib import FULL, figure


def theta(t):
    return 1 + 2 * sum(math.exp(-math.pi * n * n * t) for n in range(1, 41))


TS = [0.2 + k * 0.02 for k in range(141)]
DOTS = [(t, math.sqrt(t) * theta(t)) for t in [0.25 * k for k in range(1, 13)]]
for t, y in DOTS:
    assert abs(theta(1 / t) - y) < 1e-12
assert abs(theta(1.0) - math.pi ** 0.25 / math.gamma(0.75)) < 1e-14 and round(theta(1.0), 4) == 1.0864
assert theta(3) - 1 < 2 * math.exp(-3 * math.pi) * 1.001

ALT = ("Two curves over the interval from 0.2 to 3. The first falls from about 2.2 toward the level 1. The second "
       "rises from 1 at t = 0.2 like a square root; dots lie on it. The curves cross at t = 1 at the height 1.086.")


@figure("n5-gz-theta", size=(FULL * 0.55, 1.6), aspect="auto", alt=ALT)
def theta_fig(c):
    c.axes(0, 3.1, 0, 2.4, xlabel="t", ylabel="", xticks=[1, 2, 3], yticks=[1, 2])
    c.curve([(t, theta(t)) for t in TS], color="accent")
    c.curve([(t, theta(1 / t)) for t in TS], color="ink")
    for p in DOTS:
        c.point(p, r=1.3, hollow=True)
    c.label((0.32, theta(0.32)), r"\theta(t)", pos="right", size="footnotesize")
    c.label((2.6, theta(1 / 2.6)), r"\theta(1/t)", pos="above left", size="footnotesize")
