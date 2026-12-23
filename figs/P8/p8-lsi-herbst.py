"""P8, Chapter 5, fig:lsi-herbst. The function H(l) = log E exp(l(Z - EZ)) / l for three functions of a Gaussian vector.

Z is one coordinate g1 (then H(l) = l/2), |g1|, or the largest of 10 coordinates. The means are integrals on a fine
grid. The program checks for l up to 3 that H is at most l/2 and that its slope is at most 1/2, and it checks the
exact formula 2 exp(l^2/2) Phi(l) for the second function.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

X = np.linspace(-10, 14, 48001)
STEP = X[1] - X[0]
PHI = np.exp(-X * X / 2) / math.sqrt(2 * math.pi)
CDF = np.array([math.erfc(-x / math.sqrt(2)) / 2 for x in X])
LAWS = {"line": (X, PHI * STEP), "abs": (np.abs(X), PHI * STEP), "max": (X, 10 * CDF**9 * PHI * STEP)}
L = np.linspace(0.02, 3, 150)


def curve(z, w):
    assert math.isclose(w.sum(), 1, abs_tol=1e-6)
    mean = (w * z).sum()
    return [(t, math.log((w * np.exp(t * (z - mean))).sum()) / t) for t in L]


H = {k: curve(*v) for k, v in LAWS.items()}
assert all(math.isclose(h, t / 2, abs_tol=1e-6) for t, h in H["line"])
for k in ("abs", "max"):
    assert all(h <= t / 2 for t, h in H[k])
    assert all(q[1] - p[1] <= (q[0] - p[0]) / 2 for p, q in zip(H[k], H[k][1:]))
MEAN = math.sqrt(2 / math.pi)
for t, h in H["abs"][::20]:
    exact = t * t / 2 + math.log(math.erfc(-t / math.sqrt(2))) - t * MEAN
    assert math.isclose(h, exact / t, abs_tol=1e-6)

ALT = ("Three curves that start at 0 over lambda from 0 to 3. The dashed line of slope one half is on top. The solid "
       "curve for the absolute value is below it, and the dotted curve for the largest of ten is the lowest.")


@figure("p8-lsi-herbst", size=(WIDE * 0.95, 2.1), aspect="auto", alt=ALT)
def herbst(a):
    a.axes(0, 3.1, 0, 1.6, xlabel=r"\lambda", ylabel="H", xticks=[1, 2, 3], yticks=[0.5, 1, 1.5],
           yticklabels=["0.5", "1", "1.5"], origin=(0, 0), over=0.03)
    a.curve([(0, 0)] + H["line"], color="ink", width=0.9, dash="dashed")
    a.curve([(0, 0)] + H["abs"], color="accent", width=1.2)
    a.curve([(0, 0)] + H["max"], color="ink", width=1.2, dash="dotted")
    assert H["max"][-1][1] < H["abs"][-1][1]
