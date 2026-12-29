"""C17, Chapter 2, fig:lcvf-biconjugate. A function with two wells, its closed convex hull and its conjugate.

(a) f(x) = min((x + 1)^2, (x - 2)^2 + 1). Its biconjugate f** is (x + 1)^2 up to x = -5/6, the common tangent of
slope 1/3 from (-5/6, 1/36) to (13/6, 37/36), and (x - 2)^2 + 1 after it. (b) The conjugate is the maximum of the
conjugates of the two wells, f*(y) = y^2/4 + max(-y, 2y - 1), with a corner at y = 1/3. The program computes f* and
f** on grids and compares them with these formulas.
"""

import numpy as np

from mhb.figlib import FULL, figure


def f(x):
    return np.minimum((x + 1) ** 2, (x - 2) ** 2 + 1)


A, B, S = -5 / 6, 13 / 6, 1 / 3
FA, FB = (A + 1) ** 2, (B - 2) ** 2 + 1
assert abs(FA - 1 / 36) < 1e-15 and abs(FB - 37 / 36) < 1e-15
assert abs((FB - FA) / (B - A) - S) < 1e-14 and abs(2 * (A + 1) - S) < 1e-14 and abs(2 * (B - 2) - S) < 1e-14


def hull(x):
    if x <= A:
        return (x + 1) ** 2
    if x >= B:
        return (x - 2) ** 2 + 1
    return FA + S * (x - A)


def fstar(y):
    return y * y / 4 + max(-y, 2 * y - 1)


XS = np.linspace(-8, 10, 36001)
FS = f(XS)
for y in (-2.0, -0.5, 0.0, S, 0.8, 2.5):
    assert abs(np.max(y * XS - FS) - fstar(y)) < 1e-6, y
YS = np.linspace(-6, 6, 4801)
CONJ = np.array([np.max(y * XS - FS) for y in YS])
for x in (-2.0, -1.0, A, 0.0, 1.0, 2.0, B, 3.0):
    assert abs(np.max(x * YS - CONJ) - hull(x)) < 2e-3, x
assert abs(-S - (2 * S - 1)) < 1e-15                    # the two pieces of f* meet at y = 1/3

ALT = ("Two panels. (a) A curve with two wells, the left one touching the axis at x = -1 and the right one at height "
       "1 above x = 2, and a thick line of small slope that bridges the wells from below and touches each of them. "
       "(b) A convex curve with a visible corner at y = 1/3, marked by a dot.")


@figure("c17-lcvf-biconjugate", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def biconjugate(a, b):
    a.view(-3.3, 4.9, -0.9, 4.4)
    a.axes(-3.0, 4.4, 0, 4.0, xlabel="x", ylabel="", xticks=[-1, 1, 2], yticks=[2, 3])
    a.function(lambda x: float(f(x)), -3.0, 4.4, n=600, ymax=4.0, color="accent", width=0.8)
    a.function(hull, -3.0, 4.4, n=600, ymax=4.0, color="ink", width=1.4)
    a.point((A, FA), r=1.5)
    a.point((B, FB), r=1.5)
    a.label((-2.4, f(-2.4)), "f", pos="left", color="accent")
    a.label((1.4, 0.38), r"f^{**}", pos="center", size="footnotesize")
    a.caption = r"$f$ and $f^{**}$; the bridge has slope $\frac13$"
    b.view(-3.3, 3.4, -1.9, 7.0)
    b.axes(-3.0, 3.0, -1.5, 6.4, xlabel="y", ylabel="", xticks=[-2, 2], yticks=[2, 4, 6])
    b.function(fstar, -3.0, 2.7, n=600, ymax=6.4, color="accent")
    b.point((S, fstar(S)), r=1.6)
    b.label((S, fstar(S)), r"y = \tfrac13", pos="below right", size="footnotesize")
    b.label((-2.4, fstar(-2.2) - 0.1), r"f^*", pos="left", color="accent")
    b.caption = r"$f^*(y) = \frac14 y^2 + \max(-y, 2y - 1)$"
