"""C1, Chapter 5, fig:tgi-coefficients. The discrete Fourier coefficients of three periodic functions.

For N = 64 samples the program computes |c~_k|, k = 0, ..., 32, of e^{sin x}, 1/(2 - cos x) and |sin x|, and checks
them against the exact coefficients: I_k(1) for e^{sin x}, (2 - sqrt 3)^k/sqrt 3 for 1/(2 - cos x) and
2/(pi (k^2 - 1)) for even k for |sin x|. By the aliasing formula the discrete ones differ from the exact ones by
the sum of the folded coefficients; the program checks that the difference is below 1e-14 for the first two and
below 2/(pi N) for |sin x|, and that the coefficients of e^{sin x} reach the rounding floor 1e-16 by k = 16.
"""

import math

import numpy as np

from _c1 import logaxes
from _tgi import coeffs
from mhb.figlib import FULL, figure, style

N = 64
XS = 2 * math.pi * np.arange(N) / N
K = np.arange(N // 2 + 1)


def bessel_i(k, x=1.0):
    return sum((x / 2) ** (2 * m + k) / (math.factorial(m) * math.factorial(m + k)) for m in range(30))


EXACT = {
    "esin": np.array([bessel_i(k) for k in K]),
    "pole": (2 - math.sqrt(3)) ** K / math.sqrt(3),
    "abs": np.array([2 / (math.pi * (1 - k * k)) if k % 2 == 0 else 0.0 for k in K]),
}
DISC = {
    "esin": np.abs(coeffs(np.exp(np.sin(XS))))[: N // 2 + 1],
    "pole": np.abs(coeffs(1 / (2 - np.cos(XS))))[: N // 2 + 1],
    "abs": np.abs(coeffs(np.abs(np.sin(XS))))[: N // 2 + 1],
}
assert np.abs(DISC["esin"] - EXACT["esin"]).max() < 1e-14
assert np.abs(DISC["pole"] - EXACT["pole"]).max() < 1e-14
assert np.abs(DISC["abs"] - np.abs(EXACT["abs"])).max() < 2 / (math.pi * N)
assert DISC["esin"][16] < 1e-15


def show(v):
    return math.log10(max(v, 1e-17))


ALT = ("A plot of the size of the coefficients against k from 0 to 32 on a scale of powers of ten from 10^-17 to 1. "
       "The black dots for e^{sin x} fall faster and faster and reach the rounding level of 10^-16 by k = 14, then "
       "scatter there. The accent dots for 1/(2 - cos x) fall along a straight line, a factor 0.27 per step, and "
       "reach 10^-16 near k = 28. The hollow dots for |sin x| fall slowly, like 1/k^2, to about 10^-3.")


@figure("c1-tgi-coefficients", size=(FULL, 2.3), aspect="auto", alt=ALT)
def coefficients(c):
    logaxes(c, 0, 32, -17, 0, xlabel="k", xticks=[0, 8, 16, 24, 32], yticks=[-16, -12, -8, -4, 0], xlog=False,
            xticklabels=["0", "8", "16", "24", "32"], over=1)
    for k in K:
        c.point((float(k), show(DISC["esin"][k])), r=1.4)
        c.point((float(k), show(DISC["pole"][k])), r=1.4, color="accent")
        if k % 2 == 0:
            c.point((float(k), show(DISC["abs"][k])), r=1.6, hollow=True)
    c.segment((0, -16 + math.log10(2.2)), (32, -16 + math.log10(2.2)), color="muted", width=style.CONSTR,
              dash="dashed")
    c.label((6, show(DISC["esin"][6])), r"e^{\sin x}", pos="below left", size="footnotesize", gap=3)
    c.label((20, show(DISC["pole"][20])), r"1/(2 - \cos x)", pos="above right", size="footnotesize", color="accent",
            gap=3)
    c.label((28, show(DISC["abs"][28])), r"\lvert \sin x \rvert", pos="above", size="footnotesize", gap=4)
