"""N15, Chapter 5, fig:dbar-weights. Three weights along the real axis of the plane.

The program checks the integral of the first weight, and that the third one is the first one divided by |z|^2.
"""

import numpy as np

from mhb.figlib import WIDE, figure

TOP = 2.35


def phi(x, k):
    return (1, 2, 1)[k] * x ** 2 + (np.log(x ** 2) if k == 2 else 0)


r = np.linspace(1e-6, 8, 80001)
g = 2 * np.pi * r * np.exp(-phi(r, 0))
assert np.isclose(np.sum((g[1:] + g[:-1]) / 2 * np.diff(r)), np.pi)
assert np.allclose(np.exp(-phi(r, 2)), np.exp(-phi(r, 0)) / r ** 2)
q = np.linspace(0.3, 1, 70001)
START = q[np.argmax(np.exp(-phi(q, 2)) <= TOP)]

ALT = ("A chart over the real axis from -2.2 to 2.2. Two curves have the height 1 at 0 and fall to both sides, and the "
       "dashed one is narrower. A third curve has two branches. They go up without bound on both sides of 0 and "
       "cross the wider curve at -1 and at 1.")


@figure("n15-dbar-weights", size=(WIDE * 0.75, 2.3), alt=ALT)
def weights(c):
    c.view(-2.75, 2.75, -0.32, 2.6)
    c.axes(-2.3, 2.3, 0, 2.3, xlabel="x", ylabel="", xticks=(-1, 0, 1), yticks=(1, 2), zero="", over=0.15,
           origin=(-2.3, 0))
    x = np.linspace(-2.2, 2.2, 177)
    c.path(np.column_stack([x, np.exp(-phi(x, 0))]), color="ink", width=1.2)
    c.path(np.column_stack([x, np.exp(-phi(x, 1))]), color="ink", width=1.0, dash="dashed")
    t = np.linspace(START, 2.2, 90)
    for s in (-1, 1):
        c.path(np.column_stack([s * t, np.exp(-phi(t, 2))]), color="accent", width=1.4)
    c.label((0, 1), r"e^{-\lvert z \rvert^2}", pos="above", size="footnotesize", gap=3)
    c.label((0, 0.36), r"e^{-2 \lvert z \rvert^2}", pos="center", size="footnotesize")
    c.label((0.72, 1.75), r"\lvert z \rvert^{-2} e^{-\lvert z \rvert^2}", pos="right", size="footnotesize",
            color="accent")
