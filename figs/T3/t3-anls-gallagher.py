"""T3, Chapter 10, fig:anls-gallagher. A value of f = |S|^2 at a peak and the mean of f over an interval I round it.

The program takes S for Lambda(n), n <= 100, u = 1/3 and an interval of length 1/90. It checks that f(u) is above the mean,
and that the difference is at most half of the integral of |f'|, as in Gallagher's inequality."""

import numpy as np

from _anls import mangoldt, trig
from mhb.figlib import FULL, figure

A, U, D = mangoldt(100), 1 / 3, 1 / 90


def f(x):
    return np.abs(trig(A, x)) ** 2


I = np.linspace(U - D / 2, U + D / 2, 2001)
G = f(I)
FU, MEAN, HALFVAR = float(f([U])[0]), float((G[1:] + G[:-1]).mean() / 2), float(np.abs(np.diff(G)).sum() / 2)
print(FU, MEAN, HALFVAR)
assert abs(FU - 40.451 ** 2) < 1 and MEAN < FU <= MEAN + HALFVAR
X = np.linspace(U - 0.02, U + 0.02, 241)
ALT = ("A curve with one high narrow peak and low hills at both sides. A dot marks the value f(u) near the top. A shaded band "
       "below shows the interval I around u. A dashed horizontal line over I is the mean, at about %d percent of the value "
       "f(u). A vertical arrow goes from the dashed line up to the dot." % round(100 * MEAN / FU))


@figure("t3-anls-gallagher", size=(FULL * 0.9, 2.5), aspect="auto", alt=ALT)
def value(c):
    a, b = U - D / 2, U + D / 2
    c.region([(a, 0), (b, 0), (b, MEAN), (a, MEAN)])
    c.axes(U - 0.02, U + 0.02, 0, 1800, xlabel="x", ylabel="", xticks=[a, U, b], xticklabels=[r"u - \frac\delta2", "u", r"u + \frac\delta2"],
           yticks=(), origin=(U - 0.02, 0), over=0.0006, zero="")
    c.curve(list(zip(X, f(X))))
    c.segment((a, MEAN), (b, MEAN), dash="dashed", width=1.0)
    c.arrow((U, MEAN), (U, FU - 40), width=0.8)
    c.point((U, FU), r=2.0)
    c.label((U, FU), "f(u)", pos="above", size="small")
    c.label((b, MEAN), r"\frac1\delta \int_I f", pos="right", size="small", gap=4)
    c.label((U + 0.012, float(f([U + 0.012])[0])), "f(x)", pos="above", size="small", color="accent", gap=5)
