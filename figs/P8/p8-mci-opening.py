"""P8, Chapter 7, fig:mci-opening. Images of the unit circle under the exponentials of two matrices.

The program computes e^A, e^B, e^(A+B) and e^(A/2) e^B e^(A/2) by eigenvectors for A = diag(1, -1) and B with the rows
(0, 1) and (1, 0), and checks the two traces 2 cosh(sqrt 2) = 4.356 and 2 cosh(1)^2 = 4.762.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A, B = np.diag([1.0, -1.0]), np.array([[0.0, 1.0], [1.0, 0.0]])


def exp(m):
    d, q = np.linalg.eigh(m)
    return (q * np.exp(d)) @ q.T


SUM = exp(A + B)
SPLIT = exp(A / 2) @ exp(B) @ exp(A / 2)
assert math.isclose(np.trace(SUM), 2 * math.cosh(math.sqrt(2)), rel_tol=1e-12)
assert math.isclose(np.trace(SPLIT), 2 * math.cosh(1) ** 2, rel_tol=1e-12)
assert math.isclose(np.trace(exp(A) @ exp(B)), np.trace(SPLIT), rel_tol=1e-12)
assert np.allclose([np.trace(SUM), np.trace(SPLIT)], [4.356, 4.762], atol=5e-4)
T = np.linspace(0, 2 * math.pi, 181)
CIRCLE = np.array([np.cos(T), np.sin(T)])

ALT = ("Two panels with ellipses around the origin and a small dotted unit circle. (a) A long thin ellipse along the "
       "horizontal axis and an equal dashed one along the diagonal. (b) Two long thin ellipses between these two "
       "directions, with nearly the same direction, where the dashed one is a little longer and thinner.")


@figure("p8-mci-opening", size=(FULL, 1.75), panels=2, alt=ALT)
def opening(a, b):
    for c, full, dashed, words in ((a, exp(A), exp(B), r"$e^A$ and $e^B$"),
                                   (b, SUM, SPLIT, r"$e^{A+B}$ and $e^{A/2} e^B e^{A/2}$")):
        c.axes(-4.4, 4.4, -2.5, 2.5, xlabel="", ylabel="", xticks=[-4, 4], yticks=[-2, 2], zero="", over=0.3)
        c.curve([tuple(p) for p in CIRCLE.T], color="muted", width=0.8, dash="dotted")
        c.curve([tuple(p) for p in (full @ CIRCLE).T], color="accent", width=1.3)
        c.curve([tuple(p) for p in (dashed @ CIRCLE).T], color="ink", width=0.9, dash="dashed")
        c.caption = words
