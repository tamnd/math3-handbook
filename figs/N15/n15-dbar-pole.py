"""N15, Chapter 5, fig:dbar-pole. A weight with a pole, and two solutions of one equation on the real axis.

The program checks that log |z|^2 and |z|^(-2) belong together, that the two solutions have the difference 1/4, and
that only the solution with the value 0 at 0 has a finite weighted integral.
"""

import numpy as np

from mhb.figlib import WIDE, figure

LOW, TOP = -4.2, 5.2


def weight(x):
    return np.log(x ** 2)


x = np.linspace(0.05, 2, 500)
assert np.allclose(np.exp(-weight(x)), 1 / x ** 2)


def integral(c, eps):
    """The integral of |z^2/2 + c|^2 |z|^(-2) over eps < |z| < 1, for the bar of z, by polar coordinates."""
    return 2 * np.pi * ((1 - eps ** 4) / 16 - c ** 2 * np.log(eps))


assert np.isclose(integral(0, 1e-9), np.pi / 8) and integral(0.25, 1e-9) > 2 * integral(0.25, 1e-3)
assert np.isclose(integral(0.25, 1e-9) - integral(0.25, 1e-3), np.pi / 8 * np.log(1e6))
A = np.exp(LOW / 2)
B = 1 / np.sqrt(TOP)

ALT = ("Two charts over the real axis. Left: the graph of log |z|^2 goes down without bound on both sides of 0, and the "
       "graph of |z|^(-2) goes up without bound there. Right: two parabolas of the same shape. The lower one has its "
       "lowest point at 0 with the height 0, marked by a dot. The other one has its lowest point at the height 0.25, "
       "marked by a hollow dot.")


@figure("n15-dbar-pole", size=(WIDE, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def pole(a, b):
    a.view(-2.35, 2.75, -4.7, 6.2)
    a.axes(-2.1, 2.1, -4.2, 5.2, xlabel="", ylabel="", xticks=(), yticks=(), zero="", over=0.3)
    a.path([(-1, -0.12), (-1, 0.12)], color="ink", width=0.8)
    a.path([(1, -0.12), (1, 0.12)], color="ink", width=0.8)
    a.label((-1, 0), "-1", pos="below left", size="footnotesize", gap=2)
    a.label((1, 0), "1", pos="below right", size="footnotesize", gap=2)
    a.label((2.4, 0), "x", pos="right", gap=2)
    for s in (-1, 1):
        t = np.geomspace(A, 2.05, 80)
        a.path(np.column_stack([s * t, weight(t)]), color="ink", width=1.2)
        t = np.linspace(B, 2.05, 70)
        a.path(np.column_stack([s * t, 1 / t ** 2]), color="accent", width=1.4)
    a.label((0.62, 3.4), r"\lvert z \rvert^{-2}", pos="right", color="accent", size="footnotesize")
    a.label((0.45, -2.6), r"\log \lvert z \rvert^2", pos="right", size="footnotesize")
    b.view(-1.25, 1.6, -0.14, 1.02)
    b.axes(-1.1, 1.1, 0, 0.85, xlabel="x", ylabel="", xticks=(-1, 0, 1), yticks=(), zero="", over=0.07)
    t = np.linspace(-1, 1, 101)
    b.path(np.column_stack([t, t ** 2 / 2]), color="ink", width=1.2)
    b.path(np.column_stack([t, t ** 2 / 2 + 0.25]), color="accent", width=1.4)
    b.point((0, 0), r=1.9)
    b.point((0, 0.25), hollow=True, r=2.2, color="accent")
    b.label((0, 0.25), "0.25", pos="below right", size="footnotesize", gap=3)
    b.label((1, 0.5), r"\frac12 \bar z^2", pos="right", size="footnotesize", gap=3)
    b.label((1, 0.75), r"\frac12 \bar z^2 + \frac14", pos="above", size="footnotesize", color="accent", gap=3)
    a.caption, b.caption = "a weight with a pole", "two solutions"
