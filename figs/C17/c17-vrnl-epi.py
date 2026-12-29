"""C17, Chapter 6, fig:vrnl-epi. Moving wells: epi-limit and pointwise limit differ at 0.

f_k(x) = x^2 - max(0, 1 - k^2 |x - 1/k|) has a well of half width 1/k^2 at 1/k. Left of 1/k the slope is 2x - k^2 < 0
and right of it 2x + k^2 > 0 inside the well, so the minimum is f_k(1/k) = 1/k^2 - 1. The program checks this on a fine
grid for k = 2 and k = 4, and that f_k(x) = x^2 off the well. The pointwise limit is x^2 for every x (for x <= 0 and
large k the point x is outside the well); the epi-limit has the value -1 at 0, the limit of the minima.
"""

import numpy as np

from mhb.figlib import figure

KS = (2, 4)
X0, X1 = -0.75, 1.15


def fk(k, x):
    x = np.asarray(x, dtype=float)
    return x * x - np.maximum(0.0, 1.0 - k * k * np.abs(x - 1.0 / k))


def samples(k):
    xs = np.linspace(X0, X1, 1201)
    kinks = np.array([1 / k - 1 / k ** 2, 1 / k, 1 / k + 1 / k ** 2])
    return np.unique(np.concatenate([xs, kinks]))


for k in KS:
    xs = samples(k)
    ys = fk(k, xs)
    i = int(np.argmin(ys))
    assert abs(xs[i] - 1 / k) < 1e-12 and abs(ys[i] - (1 / k ** 2 - 1)) < 1e-12
    off = np.abs(xs - 1 / k) >= 1 / k ** 2
    assert np.allclose(ys[off], xs[off] ** 2)
assert all(abs(fk(k, 0.0) - 0.0) < 1e-12 for k in KS) and abs(fk(64, 0.0)) < 1e-12

ALT = ("A dashed parabola, and two accent curves that follow it except for a narrow V-shaped well each. The well "
       "of the first, thin curve is at x = 1/2 and goes down to -0.75; the well of the second, thick curve is at "
       "x = 1/4, narrower, and goes down to about -0.94. An open circle marks the origin on the parabola, and a dot "
       "at the height -1 on the vertical axis marks the value of the epi-limit at 0.")


@figure("c17-vrnl-epi", size=(3.4, 2.5), alt=ALT)
def epi(c):
    c.view(-0.95, 1.45, -1.3, 1.55)
    c.axes(X0, X1, -1.15, 1.3, xlabel="x", ylabel="", xticks=[0.5], yticks=[-1, 1], over=0.0, zero="",
           halo=("x0.5",))
    xs = np.linspace(X0, X1, 400)
    for k, w in zip(KS, (0.6, 1.4)):                    # a thin line for f_2, a thick one for f_4
        s = samples(k)
        c.curve(list(zip(s, fk(k, s))), color="accent", width=w)
    c.curve(list(zip(xs, xs * xs)), color="ink", width=0.6, dash="dashed")
    c.label((0.5, 0.25 - 1), "f_2", pos="right", size="footnotesize", color="accent", gap=4)
    c.label((0.25, 0.0625 - 1), "f_4", pos="below", size="footnotesize", color="accent", gap=4)
    c.label((1.1, 1.21), "x^2", pos="right", size="footnotesize", gap=3)
    c.point((0, 0), r=1.8, hollow=True)
    c.point((0, -1), r=1.8)
