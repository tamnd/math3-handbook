"""C1, Chapter 5, fig:tgi-aliasing. Two waves through the same samples.

The real parts cos x and cos 9x of e^{ix} and e^{i9x} on [0, 2 pi], with the N = 8 points x_j = 2 pi j/8. Since
9 = 1 + 8, e^{i9x_j} = e^{ix_j}; the program checks that the two waves agree at the points to 1e-14 and that the
discrete coefficients of e^{i9x} on 8 points are those of e^{ix}.
"""

import math

import numpy as np

from _tgi import coeffs
from mhb.figlib import FULL, figure, style

N = 8
XS = 2 * math.pi * np.arange(N) / N
assert np.abs(np.exp(9j * XS) - np.exp(1j * XS)).max() < 1e-14
C = coeffs(np.exp(9j * XS))
assert abs(C[1] - 1) < 1e-14 and np.abs(np.delete(C, 1)).max() < 1e-14
X = np.linspace(0, 2 * math.pi, 1601)

ALT = ("A plot over x from 0 to 2 pi. The slow wave cos x makes one swing, and the fast wave cos 9x, in the accent "
       "colour, makes nine. Eight dots at the points 2 pi j/8 lie on both curves: at these points the two waves "
       "have the same values.")


@figure("c1-tgi-aliasing", size=(FULL, 1.9), aspect="auto", alt=ALT)
def aliasing(c):
    c.axes(0, 2 * math.pi, -1.25, 1.25, xlabel="x", ylabel="", xticks=[0, math.pi / 2, math.pi, 3 * math.pi / 2,
           2 * math.pi], yticks=[-1, 0, 1], xticklabels=["0", r"\pi/2", r"\pi", r"3\pi/2", r"2\pi"], origin=(0, -1.25),
           zero="", over=0.3, grid=True)
    c.curve([(float(x), float(math.cos(9 * x))) for x in X], color="accent", width=style.VECTOR)
    c.curve([(float(x), float(math.cos(x))) for x in X], color="ink", width=style.CURVE)
    for x in XS:
        c.point((float(x), math.cos(x)), r=1.8)
    c.label((2.0, math.cos(2.0)), r"\cos x", pos="below left", size="footnotesize", gap=3, halo=True)
    c.label((4.55, 1.0), r"\cos 9x", pos="above", size="footnotesize", color="accent", gap=2)
