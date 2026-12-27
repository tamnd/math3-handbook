"""N15, Chapter 5, fig:dbar-cutoffs. Cut-off functions near a boundary point and a common bound for their slopes.

The program checks that the function on the right is at least 1, is 1 on K and lies above the squares of all slopes.
"""

import numpy as np

from mhb.figlib import WIDE, figure

FALL = ((0.24, 0.68), (0.5, 0.84), (0.7, 0.96))
KEND = 0.2
TOP = 60


def step(x, a, b):
    u = np.clip((x - a) / (b - a), 0, 1)
    return u * u * (3 - 2 * u)


def slope(x, a, b):
    u = np.clip((x - a) / (b - a), 0, 1)
    return 6 * u * (1 - u) / (b - a)


def common(x):
    return 1 + 24 * step(x, KEND, 0.4) + 11 * step(x, 0.45, 0.66) + 24 * step(x, 0.64, 0.84) + 400 * np.maximum(
        x - 0.86, 0) ** 2 / (1 - x)


X = np.linspace(0, 0.999, 4000)
E = common(X)
assert np.all(E >= 1) and np.allclose(E[X <= KEND], 1) and np.all(np.diff(E) >= 0)
for f in FALL:
    assert np.all(slope(X, *f) ** 2 <= E)
    assert np.allclose(-np.gradient(1 - step(X, *f), X)[2:-2], slope(X, *f)[2:-2], atol=0.05)
END = X[np.argmax(E > TOP)]

ALT = ("Two charts over the interval from 0 to 1, with a dashed line at 1. Left: three curves start at the height 1 and "
       "fall to 0 one after the other. The later a curve falls, the steeper it is. Right: three humps, higher and "
       "narrower from left to right. One curve lies above all of them. It is low and constant on a marked "
       "segment K next to 0, and then it goes up to the top near 1.")


@figure("n15-dbar-cutoffs", size=(WIDE, 2.5), panels=2, aspect="auto", share=False, alt=ALT)
def cutoffs(a, b):
    a.view(-0.14, 1.2, -0.2, 1.24)
    a.axes(0, 1.04, 0, 1.1, xlabel="x", ylabel="", xticks=(1,), yticks=(1,), zero="0", over=0.06)
    a.path([(1, 0), (1, 1.1)], color="muted", width=0.7, dash="dashed")
    b.view(-0.14, 1.2, -0.2 * TOP, 1.13 * TOP)
    b.axes(0, 1.04, 0, TOP, xlabel="x", ylabel="", xticks=(1,), yticks=(), zero="0", over=0.06)
    b.path([(1, 0), (1, TOP)], color="muted", width=0.7, dash="dashed")
    for k, f in enumerate(FALL):
        x = np.linspace(*f, 50)
        a.path([(0, 1), *zip(x, 1 - step(x, *f))], color="ink", width=1.1)
        y = slope(x, *f) ** 2
        b.path(np.column_stack([x, y]), color="ink", width=1.1)
        m = (f[0] + f[1]) / 2
        a.label((m, 0.5), rf"\eta_{k + 1}", pos="left", size="footnotesize", gap=3)
        b.label((m, y.max()), rf"\eta_{k + 1}'^2", pos="above", size="footnotesize", gap=2)
    x = np.linspace(0, END, 160)
    b.path(np.column_stack([x, common(x)]), color="accent", width=1.4)
    b.label((0.42, 27), r"e^\psi", pos="above left", color="accent", gap=2)
    b.path([(0, 0), (KEND, 0)], color="ink", width=2.2)
    b.label((KEND / 2 + 0.03, 0), "K", pos="below", size="footnotesize", gap=4)
    a.caption, b.caption = "the functions", "their slopes and a bound"
