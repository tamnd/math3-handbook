"""P8, Chapter 5, fig:lsi-maximum. The variance of the largest of n independent standard normal variables.

The density of the maximum is n Phi(x)^(n-1) phi(x). The program integrates it on a fine grid for n from 1 to 10^6 and
checks the values of the text, for n = 2 also the exact value 1 - 1/pi. The bound 1 is the Gaussian Poincare inequality.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

X = np.linspace(-10, 12, 44001)
H = X[1] - X[0]
UPPER = np.array([math.erfc(x / math.sqrt(2)) / 2 for x in X])
PHI = np.exp(-X * X / 2) / math.sqrt(2 * math.pi)


def moments(n):
    if n == 1:
        w = PHI * H
    else:
        with np.errstate(divide="ignore"):
            w = n * np.exp((n - 1) * np.log1p(-UPPER)) * PHI * H
    assert math.isclose(w.sum(), 1, abs_tol=1e-6)
    mean = (w * X).sum()
    return mean, (w * (X - mean) ** 2).sum()


NS = [10 ** (k / 10) for k in range(61)]
CURVE = [(math.log10(n), moments(n)[1]) for n in NS]
DOTS = [(k, moments(10**k)[1]) for k in range(7)]
VAR = {n: moments(n)[1] for n in (1, 2, 10, 1000, 10**6)}
assert math.isclose(VAR[1], 1, abs_tol=1e-6) and math.isclose(VAR[2], 1 - 1 / math.pi, abs_tol=1e-6)
for n, v, p in ((10, 0.344, 0.79), (1000, 0.123, 0.85), (10**6, 0.062, 0.85)):
    assert math.isclose(VAR[n], v, abs_tol=5e-4) and math.isclose(VAR[n] * math.log(n), p, abs_tol=5e-3), (n, VAR[n])
assert math.isclose(math.sqrt(VAR[10**6]), 0.25, abs_tol=5e-3)
assert all(p[1] > q[1] for p, q in zip(CURVE, CURVE[1:]))

ALT = ("A curve over n from 1 to a million on a logarithmic scale. It starts at 1, falls to 0.34 at n = 10 and then "
       "slowly to 0.06 at a million, with dots at the powers of 10. A dashed horizontal line at height 1.")


@figure("p8-lsi-maximum", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def maximum(a):
    a.axes(0, 6.2, 0, 1.15, xlabel="n", ylabel=r"\text{variance}", xticks=list(range(7)),
           xticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5", "10^6"], yticks=[0.25, 0.5, 0.75, 1],
           yticklabels=["0.25", "0.5", "0.75", "1"], origin=(0, 0), over=0.03, zero="")
    a.segment((0, 1), (6.2, 1), color="muted", width=0.9, dash="dashed")
    a.curve(CURVE, color="accent", width=1.2)
    for p in DOTS:
        a.point(p, color="accent", r=1.6)
