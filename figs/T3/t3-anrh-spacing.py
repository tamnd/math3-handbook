"""T3, Chapter 12, fig:anrh-spacing. The histogram of the normalized spacings delta_n of the first 1 000 zeros.

The program finds the zeros by sign changes of Z(t) up to 1419.6 and checks the numbers of the text for the 649 zeros up to 1 000.
The solid curve is Wigner's density for random Hermitian matrices, the dashed one belongs to independent points."""

from math import exp, isclose, pi

import numpy as np

from _anzf import zeros
from mhb.figlib import FULL, figure, tint

G = zeros(14, 1419.6, 0.02)
assert len(G) == 1000 and isclose(G[-1], 1419.4225, abs_tol=1e-3), (len(G), G[-1])
D = np.diff(G) / (2 * pi) * np.log(G[:-1] / (2 * pi))
D1 = D[:648]
assert int((G <= 1000).sum()) == 649 and int((D1 < 0.5).sum()) == 45
assert np.allclose([D1.mean(), D1.min(), D1.max()], [0.99841, 0.236315, 2.201381], atol=2e-5)
W, TOP = 0.1, 2.8
K, E = np.histogram(D, bins=np.round(np.arange(0, TOP + W / 2, W), 6))
assert K.sum() == len(D) == 999 and K[0] == 0 and K[1] == 3
U = np.linspace(0, TOP, 200)


def wigner(u):
    return 32 / pi ** 2 * u * u * np.exp(-4 * u * u / pi)


s = np.linspace(0, 12, 24001)
assert isclose(wigner(s).sum() * 0.0005, 1, abs_tol=1e-6) and isclose((s * wigner(s)).sum() * 0.0005, 1, abs_tol=1e-6)
assert isclose(648 * (1 - exp(-0.5)), 255, abs_tol=0.1)
ALT = ("A histogram of spacings between 0 and 2.8 with bars of width 0.1. There is no bar below 0.1 and a very low one "
       "next to it, the highest bars are between 0.7 and 1, and few spacings are above 2. The solid curve starts at 0, "
       "rises to about 0.94 near 0.9 and falls, close to the tops of the bars. The dashed curve falls from 1 and does "
       "not fit the bars.")


@figure("t3-anrh-spacing", size=(FULL * 0.95, 2.9), aspect="auto", alt=ALT)
def spacing(c):
    top = 1.2
    assert K.max() / len(D) / W < top
    for k, a in zip(K, E):
        if k:
            h = k / len(D) / W
            c.polygon([(a, 0), (a + W, 0), (a + W, h), (a, h)], fill=tint("series1", 0.75), color="muted", width=0.4)
    c.axes(0, TOP, 0, top, xlabel=r"\delta", ylabel="", xticks=[0.5, 1, 1.5, 2, 2.5], yticks=[0.5, 1], origin=(0, 0), over=0.08, zero="0")
    c.curve(list(zip(U, wigner(U))), color="ink", width=1.4)
    c.curve(list(zip(U, np.exp(-U))), color="series2", dash="dashed", width=1.1)
