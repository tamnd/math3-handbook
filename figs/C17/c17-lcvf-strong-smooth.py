"""C17, Chapter 2, fig:lcvf-strong-smooth. A strongly convex function with a corner, and its smooth conjugate.

(a) f(x) = |x| + x^2/2, which is 1-strongly convex and has a corner at 0 with the slopes [-1, 1]. (b) Its conjugate
f*(y) = ((|y| - 1)_+)^2 / 2, which is 0 on [-1, 1] and has a derivative with Lipschitz constant 1. The program
computes f* on a grid, checks that f - x^2/2 is convex, and checks the Lipschitz bound of the derivative of f*.
"""

import numpy as np

from mhb.figlib import FULL, figure


def f(x):
    return abs(x) + 0.5 * x * x


def fstar(y):
    return 0.5 * max(abs(y) - 1, 0.0) ** 2


def dfstar(y):
    return float(np.sign(y)) * max(abs(y) - 1, 0.0)


XS = np.linspace(-10, 10, 200001)
FS = np.abs(XS) + 0.5 * XS * XS
for y in (-3.0, -1.0, -0.4, 0.0, 0.7, 1.5, 2.5):
    assert abs(np.max(y * XS - FS) - fstar(y)) < 1e-8, y
G = np.abs(XS)                                           # f - x^2/2 = |x| is convex
assert np.all(G[1:-1] <= 0.5 * (G[:-2] + G[2:]) + 1e-12)
P2 = np.linspace(-4, 4, 801)
for s in P2[::40]:
    for t in P2[::37]:
        assert abs(dfstar(s) - dfstar(t)) <= abs(s - t) + 1e-12

ALT = ("Two panels. (a) A convex curve through the origin with a sharp corner there, rising on both sides. "
       "(b) A convex curve that lies flat on the horizontal axis between -1 and 1 and rises smoothly outside that "
       "interval, with dots at -1 and 1.")


@figure("c17-lcvf-strong-smooth", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def strong_smooth(a, b):
    a.view(-2.6, 2.8, -0.6, 4.4)
    a.axes(-2.4, 2.4, 0, 4.0, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[1, 2, 3])
    a.function(f, -2.2, 2.2, n=401, ymax=4.0)
    a.point((0, 0), r=1.5)
    a.label((1.6, f(1.6)), r"\lvert x \rvert + \tfrac12 x^2", pos="right", color="accent", size="footnotesize")
    a.caption = r"$f$: $1$-strongly convex, a corner at $0$"
    b.view(-3.6, 3.8, -0.6, 2.4)
    b.axes(-3.4, 3.4, 0, 2.0, xlabel="y", ylabel="", xticks=[-3, -1, 1, 3], yticks=[1, 2])
    b.function(fstar, -3.0, 3.0, n=601, ymax=2.0)
    b.point((-1, 0), r=1.5)
    b.point((1, 0), r=1.5)
    b.label((2.6, fstar(2.6)), r"f^*", pos="left", color="accent")
    b.caption = r"$f^* = \frac12 ((\lvert y \rvert - 1)_+)^2$: flat on $[-1, 1]$"
