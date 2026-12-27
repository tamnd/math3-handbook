"""N24, Chapter 7, fig:siec-regularizer. The operator A, its regularizer B, and the compact part that is left.

The program checks the picture for a(t) = 3 + (t + 1/t)/2 and b(t) = t on the unit circle, with matrices for the frequencies
from -20 to 20: (aI - bS)(aI + bS) - (a^2 - b^2)I has only few entries that are not 0.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

M = 24
_n = np.arange(-M, M + 1)


def times(coeff):
    return sum(c * np.eye(2 * M + 1, k=-j) for j, c in coeff.items())


_a, _b = times({0: 3, 1: 0.5, -1: 0.5}), times({1: 1})
_s = np.diag(np.where(_n >= 0, 1.0, -1.0))
_d = (_a - _b @ _s) @ (_a + _b @ _s) - (_a @ _a - _b @ _b)
_mid = _d[4:-4, 4:-4]
assert 0 < (np.abs(_mid) > 1e-12).sum() <= 6 and np.linalg.matrix_rank(_mid) <= 3

ALT = ("Two boxes with the space L two of Gamma. An upper arrow with the letter A goes from the left box to the right one, and "
       "a lower arrow with the letter B goes back. Below the left box a small box holds the result B A = I + K 1, with the word "
       "compact next to K 1.")


@figure("n24-siec-regularizer", size=(FULL * 0.72, 1.7), alt=ALT)
def regularizer(c):
    for x in (0, 5.6):
        c.rounded_rect(x, -0.6, x + 1.8, 0.6, 0.15, color="ink", width=0.8, fill=tint("light", 0.4))
        c.label((x + 0.9, 0), r"L^2(\Gamma)", pos="center")
    c.arrow((1.95, 0.3), (5.45, 0.3), width=1.0, color="series1")
    c.arrow((5.45, -0.3), (1.95, -0.3), width=1.0, color="series2")
    c.label((3.7, 0.3), r"A = aI + bS + K", pos="above", size="footnotesize", color="series1", gap=3)
    c.label((3.7, -0.3), r"B = \frac{1}{a^2 - b^2}(aI - bS)", pos="below", size="footnotesize", color="series2", gap=3)
    c.label((0.9, -0.6), r"BA = I + K_1", pos="below", size="footnotesize", gap=12)
    c.text((1.4, -0.6), "compact", pos="below", size="scriptsize", color="muted", gap=27)
