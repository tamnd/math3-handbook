"""P8, Chapter 7, fig:mci-lieb. The function f(A) = tr exp(H + log A) on a segment of matrices, and its chord.

Here A_0 = diag(4, 1/10), A_1 = diag(1/10, 4), and H has the rows (0, 1) and (1, 0). The matrix H + log A_s is 2 x 2, so
f has a closed form with cosh; the program checks it, and checks that all second differences are negative.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

H = np.array([[0.0, 1.0], [1.0, 0.0]])
S = np.linspace(0, 1, 201)


def f(s):
    d = (1 - s) * np.array([4, 0.1]) + s * np.array([0.1, 4])
    return float(np.sum(np.exp(np.linalg.eigvalsh(H + np.diag(np.log(d)))))), d


F = np.array([f(s)[0] for s in S])
for s in (0.0, 0.3, 0.5):
    v, d = f(s)
    half = math.log(d[0] / d[1]) / 2
    assert math.isclose(v, 2 * math.sqrt(d[0] * d[1]) * math.cosh(math.hypot(half, 1)), rel_tol=1e-12)
assert np.all(np.diff(F, 2) < 0)
assert math.isclose(F[0], F[-1], rel_tol=1e-12)
print("ends and middle", F[0], F[100])

ALT = ("A solid curve over s from 0 to 1 rises from 5.2 to a maximum of 6.3 at s = 1/2 and falls back in the same way. "
       "It bends down everywhere and is above its chord, a dashed horizontal line.")
assert np.allclose([F[0], F[100]], [5.2, 6.3], atol=0.05)


@figure("p8-mci-lieb", size=(0.85 * FULL, 1.6), aspect="auto", alt=ALT)
def lieb(c):
    c.axes(0, 1, 4, 6.6, xlabel="$s$", ylabel="", xticks=[0.5, 1], yticks=[5, 6], origin=(0, 4), over=0.03, zero="")
    c.curve([(float(s), float(v)) for s, v in zip(S, F)], color="accent", width=1.3)
    c.segment((0, F[0]), (1, F[-1]), color="ink", width=0.9, dash="dashed")
