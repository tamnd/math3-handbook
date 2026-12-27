"""N15, Chapter 12, fig:otex-approximation. The weight log |z| on the unit disc and two of Demailly's approximations.

The kernels come from the series eq:otex-log-kernel. The program checks the bounds of eq:otex-demailly at the points of
the picture, and the closed form for m = 4.
"""

import numpy as np

from mhb.figlib import WIDE, figure


def approx(x, m):
    k = np.arange(m // 2, m // 2 + 3000)
    return np.log(np.sum((k + 1 - m / 2) * np.power.outer(x * x, k), axis=-1) / np.pi) / m


x = np.concatenate([np.geomspace(0.012, 0.1, 40), np.linspace(0.105, 0.985, 160)])
PHI, ONE, FOUR = np.log(x), approx(x, 1), approx(x, 4)
assert np.allclose(FOUR, np.log(x) - np.log(1 - x * x) / 2 - np.log(np.pi) / 4)
for m, v in ((1, ONE), (4, FOUR)):
    assert np.all(v >= PHI - np.log(4 * np.pi) / m)
    for part in (0.3, 0.9):
        rad = part * (1 - x)
        assert np.all(v <= np.log(x + rad) - np.log(np.pi * rad ** 2) / m + 1e-9)
assert np.isclose(approx(np.array([1e-6]), 1)[0], np.log(1 / (2 * np.pi)))
LOW, TOP = -4.2, 1.6

ALT = ("A chart over |z| from 0 to 1. The graph of log |z| comes from below without bound and ends at 0. The curve for "
       "m = 4 has the same shape near 0 and stays a little below or near it up to 0.7, then it goes up. The curve for m = 1 "
       "starts at the height -1.84, is almost flat and goes up near 1.")


@figure("n15-otex-approximation", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def draw(a):
    a.view(-0.12, 1.32, -4.6, 2.35)
    a.axes(0, 1, LOW, TOP, xlabel="", ylabel="", xticks=(0.5, 1), yticks=(-4, -3, -2, -1, 1), over=0.0)
    a.path([(1, 0), (1.09, 0)], color="ink", width=0.5, arrow="->")
    a.label((1.09, 0), r"\lvert z \rvert", pos="right", gap=2)
    for v, col, w, d in ((ONE, "ink", 1.0, "dashed"), (PHI, "ink", 1.0, "solid"), (FOUR, "accent", 1.3, "solid")):
        keep = (v > LOW) & (v < TOP)
        a.path(np.column_stack([x[keep], v[keep]]), color=col, width=w, dash=d)
    a.label((0.3, approx(np.array([0.3]), 1)[0]), r"\varphi_1", pos="below right", gap=3)
    a.label((0.045, np.log(0.045)), r"\varphi", pos="above left", gap=2)
    a.label((0.12, approx(np.array([0.12]), 4)[0]), r"\varphi_4", pos="below right", gap=3, color="accent")
