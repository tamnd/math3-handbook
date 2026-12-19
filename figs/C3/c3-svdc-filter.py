"""C3, Chapter 5, fig:svdc-filter. The filter factors of the truncated SVD with the threshold lambda and of Tikhonov
regularization with the parameter lambda, as functions of sigma on a log scale, for lambda = 10^-3.

The program checks the numbers in the text: the Tikhonov factor sigma^2 / (sigma^2 + lambda^2) is 1/2 at sigma =
lambda, above 0.99 from sigma = 10 lambda on and below 0.01 up to sigma = lambda / 10, while the truncated SVD factor
jumps from 0 to 1 at sigma = lambda."""

import math

import numpy as np

from _c3 import logaxes
from mhb.figlib import WIDE, figure

LAM = 1e-3


def tik(s):
    return s * s / (s * s + LAM * LAM)


def tsvd(s):
    return 1.0 if s > LAM else 0.0


assert tik(LAM) == 0.5 and tik(10 * LAM) > 0.99 and tik(LAM / 10) < 0.01
assert tsvd(1.0001 * LAM) == 1 and tsvd(0.9999 * LAM) == 0
GRID = np.linspace(-6, 0, 241)

ALT = ("Two filter factors against sigma on a log scale from 10 to the -6 to 1, with lambda equal to 10 to the "
       "-3. The truncated SVD factor is a step: 0 to the left of lambda and 1 to the right. The Tikhonov factor "
       "is a smooth S-shaped curve that rises from near 0 at lambda over 10 through one half at lambda to near "
       "1 at 10 lambda.")


@figure("c3-svdc-filter", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def filt(c):
    logaxes(c, -6, 0.3, 0, 1.15, xlabel=r"\sigma", ylabel=r"\varphi", xticks=[-6, -5, -4, -3, -2, -1, 0],
            yticks=[0, 0.5, 1], ylog=False, yticklabels=["0", "1/2", "1"])
    t = math.log10(LAM)
    c.polyline([(-6, 0), (t, 0), (t, 1), (0, 1)], color="ink", width=1.0)
    c.polyline([(g, tik(10 ** g)) for g in GRID], color="accent", width=1.2)
    c.point((t, 0.5), r=1.8, color="accent")
    c.label((t, 0.5), r"(\lambda, 1/2)", pos="right", size="footnotesize", gap=4)
    c.label((-1.3, tik(10 ** -1.3)), r"\sigma^2 / (\sigma^2 + \lambda^2)", pos="below", size="footnotesize",
            color="accent", gap=5)
    c.label((-4.5, 0), r"\text{truncated SVD}", pos="above", size="footnotesize", gap=3)
