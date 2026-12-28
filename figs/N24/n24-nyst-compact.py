"""N24, Chapter 12, fig:nyst-compact. Twelve functions with |u| <= 1, and their images K_n u for n = 4, 8 and 16.

The kernel is (1/2) e^(xy) on [0, 1]^2, and K_n uses the trapezoid rule with n steps. The program checks that the slopes of
all 36 images are at most .52.
"""

import numpy as np

from mhb.figlib import FULL, figure

X = np.linspace(0, 1, 241)
U = [(lambda x, m=m, p=p: np.cos(m * np.pi * x + p)) for m, p in
     ((0, 0), (1, 0.4), (2, 2.0), (3, 0.9), (4, 2.6), (5, 1.5), (7, 0.2), (8, 3.0), (0, 2.0))]
U += [lambda x: np.clip(12 * (x - 0.4), -1, 1), lambda x: np.clip(6 * (0.7 - x), -1, 1), lambda x: 2 * np.abs(2 * x - 1) - 1]
assert len(U) == 12


def image(u, n, slope=False):
    y = np.linspace(0, 1, n + 1)
    w = np.full(n + 1, 1 / n)
    w[0] = w[-1] = 0.5 / n
    return 0.5 * (np.exp(np.outer(X, y)) * (y if slope else 1)) @ (w * u(y))


LEFT = [u(X) * np.ones_like(X) for u in U]
RIGHT = [image(u, n) for u in U for n in (4, 8, 16)]
assert max(np.abs(v).max() for v in LEFT) <= 1 + 1e-12
assert max(np.abs(image(u, n, True)).max() for u in U for n in (4, 8, 16)) <= 0.52
assert max(np.abs(v).max() for v in RIGHT) < 0.88

ALT = ("Two panels over the interval from 0 to 1 with the same vertical scale from -1 to 1. Left, twelve curves between -1 "
       "and 1, many of them with several waves and steep parts. Right, thirty-six curves without waves, which rise or fall "
       "slowly between -0.86 and 0.87.")
assert min(v.min() for v in RIGHT) > -0.86


@figure("n24-nyst-compact", size=(FULL, 2.4), panels=2, aspect="auto", alt=ALT)
def compact(a, b):
    for c, curves, name in ((a, LEFT, "u"), (b, RIGHT, "K_n u")):
        c.axes(0, 1.0, -1.15, 1, xlabel="x", ylabel="", xticks=[0.5, 1], xticklabels=[r"\frac12", "1"], yticks=[-1, 0, 1],
               over=0.12, zero="", origin=(0, -1.15))
        for i, v in enumerate(curves):
            k = i if c is a else i // 3
            c.polyline(list(zip(X[::2], v[::2])), color=f"series{k % 3 + 1}", width=0.6)
        c.label((0.5, 1.14), name, pos="center", size="footnotesize")
