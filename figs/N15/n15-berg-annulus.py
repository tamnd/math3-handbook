"""N15, Chapter 11, fig:berg-annulus. The kernel of an annulus and of the disc on the diagonal.

The program checks the series of the annulus with the sum over the monomials, and four values from the text.
"""

import numpy as np

from mhb.figlib import WIDE, figure

R = 0.1


def annulus(x):
    t = np.asarray(x, float) ** 2
    total = np.full_like(t, 1 / (2 * np.log(1 / R)))
    for k in range(1, 3000):
        total += k / (1 - R ** (2.0 * k)) * (t ** k + (R * R / t) ** k)
    return total / (np.pi * t)


def disc(x):
    return 1 / (np.pi * (1 - np.asarray(x, float) ** 2) ** 2)


def monomials(x, top=200):
    total = 1 / (2 * np.pi * np.log(1 / R) * x * x)
    for k in range(-top, top):
        if k != -1:
            total += x ** (2.0 * k) * (k + 1) / (np.pi * (1 - R ** (2.0 * k + 2)))
    return total


assert np.isclose(annulus(0.5), monomials(0.5, 60)) and np.isclose(annulus(0.3), monomials(0.3, 60))
assert np.isclose(annulus(0.8), 2.575, atol=1e-3) and np.isclose(disc(0.8), 2.456, atol=1e-3)
assert np.isclose(annulus(0.15), 23.8, atol=0.05) and np.isclose(disc(0.15), 0.33, atol=5e-3)
TOP = 6.5

ALT = ("A chart with |z| from 0 to 1. The solid curve comes down steeply beside a dotted vertical line at 0.1, has its "
       "lowest point near the middle and rises steeply near 1. The dashed curve starts at a small value at 0 and rises. "
       "It stays below the solid curve and comes close to it on the right.")


@figure("n15-berg-annulus", size=(WIDE * 0.75, 2.4), aspect="auto", alt=ALT)
def rings(c):
    c.view(-0.07, 1.2, -0.8, 7.4)
    c.axes(0, 1, 0, TOP, xlabel=r"\lvert z \rvert", ylabel="", xticks=(0.1, 0.5, 1), yticks=(2, 4, 6), zero="",
           over=0.07)
    c.label((0, 0), "0", pos="below left", size="footnotesize", gap=2.6)
    for x in (R, 1):
        c.path([(x, 0), (x, TOP)], color="muted", width=0.7, dash="dotted")
    x = np.linspace(0.12, 0.95, 1500)
    y = annulus(x)
    x, y = x[y <= TOP][::6], y[y <= TOP][::6]
    c.path(np.column_stack([x, y]), color="accent", width=1.4)
    x = np.linspace(0, 0.95, 1500)
    y = disc(x)
    x, y = x[y <= TOP][::10], y[y <= TOP][::10]
    c.path(np.column_stack([x, y]), color="ink", width=1.0, dash="dashed")
