"""T3, Chapter 12, fig:anrh-density. The exponents of T in the density theorems of Section 12.4.

The program checks where the curves meet and the order that the caption gives at sigma = 3/4."""

import numpy as np

from _anrh import LONG, SHORT
from mhb.figlib import FULL, figure


def carlson(s):
    return 4 * s * (1 - s)


def ingham(s):
    return 3 * (1 - s) / (2 - s)


def huxley(s):
    return 3 * (1 - s) / (3 * s - 1)


def maynard(s):
    return 15 * (1 - s) / (3 + 5 * s)


def hypothesis(s):
    return 2 * (1 - s)


assert np.allclose(ingham(0.75), huxley(0.75)) and np.allclose(ingham(0.7), maynard(0.7)) and np.allclose(huxley(0.8), maynard(0.8))
assert carlson(0.75) > ingham(0.75) > maynard(0.75) > hypothesis(0.75)
assert np.allclose([f(0.6) for f in (carlson, ingham, huxley, maynard, hypothesis)], [0.96, 0.857, 1.5, 1, 0.8], atol=6e-4)
assert np.allclose([ingham(0.75) / 0.25, maynard(0.7) / 0.3, huxley(5 / 6) * 6], [12 / 5, 30 / 13, 2])
ALT = ("Exponents of T for sigma between one half and 1, all falling to 0 at sigma = 1. Carlson's curve is the highest, except near "
       "sigma = 0.6, where the curve of Guth and Maynard starts higher. Ingham's curve is drawn up to 0.75 and "
       "Huxley's from there on, and they form a corner. The solid curve of Guth and Maynard passes under this corner "
       "between 0.7 and 0.8. The dotted straight line of the density hypothesis is below them up to 0.83.")


@figure("t3-anrh-density", size=(FULL, 3.2), aspect="auto", alt=ALT)
def density(c):
    c.axes(0.5, 1, 0, 1, xlabel=r"\sigma", ylabel="", xticks=[0.5, 0.6, 0.7, 0.8, 0.9, 1], yticks=[0.2, 0.4, 0.6, 0.8, 1], origin=(0.5, 0),
           over=0.02, zero="")
    for f, a, b, color, dash, width in ((carlson, 0.5, 1, "series2", SHORT, 1.1), (ingham, 0.5, 0.75, "series3", LONG, 1.1),
                                        (huxley, 0.75, 1, "series3", LONG, 1.1), (maynard, 0.6, 1, "series1", "solid", 1.5),
                                        (hypothesis, 0.5, 1, "ink", "dotted", 1.3)):
        s = np.linspace(a, b, 120)
        c.curve(list(zip(s, f(s))), color=color, dash=dash, width=width)
    c.point((0.75, 0.6), color="series3", r=1.8)
    c.label((0.8, carlson(0.8)), r"\text{Carlson}", pos="above right", size="footnotesize", color="series2")
    c.segment((0.592, 0.69), (0.62, ingham(0.62) - 0.008), color="muted", width=0.5)
    c.label((0.59, 0.69), r"\text{Ingham}", pos="below", size="footnotesize", color="series3")
    c.label((0.7, hypothesis(0.7)), r"\text{density hypothesis}", pos="below left", size="footnotesize")
    c.label((0.93, huxley(0.93)), r"\text{Huxley}", pos="below left", size="footnotesize", color="series3")
    c.label((0.625, maynard(0.625)), r"\text{Guth, Maynard}", pos="above right", size="footnotesize", color="series1")
