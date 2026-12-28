"""N15, Chapter 11, fig:berg-levels. Level sets of the Bergman kernel of the ball and of the bidisc.

The program checks each level curve with the formulas for the two kernels.
"""

import numpy as np

from mhb.figlib import WIDE, figure

LEVELS = (2, 3, 4, 5, 6, 7)


def ball(r, s):
    return 2 / (1 - r * r - s * s) ** 3


def bidisc(r, s):
    return 1 / ((1 - r * r) * (1 - s * s)) ** 2


def ball_curve(k):
    size = np.sqrt(1 - 2 ** ((1 - k) / 3))
    t = np.linspace(0, np.pi / 2, 60)
    return np.column_stack([size * np.cos(t), size * np.sin(t)])


def bidisc_curve(k):
    end = np.sqrt(1 - 2 ** (-k / 2))
    r = end * np.sin(np.linspace(0, np.pi / 2, 80))
    s = np.sqrt(np.maximum(1 - 2 ** (-k / 2) / (1 - r * r), 0))
    return np.column_stack([r, s])


for k in LEVELS:
    assert np.allclose(ball(*ball_curve(k).T), 2.0 ** k)
    assert np.allclose(bidisc(*bidisc_curve(k).T), 2.0 ** k)

ALT = ("Two pictures with the axes |z| and |w| from 0 to 1. Left: a quarter of a disc, with six quarter circles around 0 "
       "that lie closer together near the edge. Right: a square, with six curves around 0. The inner curves are almost "
       "round, and the outer ones come near to the corner of the square.")


@figure("n15-berg-levels", size=(WIDE * 0.95, 2.3), panels=2, alt=ALT)
def levels(a, b):
    t = np.linspace(0, np.pi / 2, 60)
    quarter = [(0, 0), *map(tuple, np.column_stack([np.cos(t), np.sin(t)]))]
    square = [(0, 0), (1, 0), (1, 1), (0, 1)]
    for c, edge, curve in ((a, quarter, ball_curve), (b, square, bidisc_curve)):
        c.view(-0.17, 1.35, -0.17, 1.25)
        c.region(edge, k=0.9)
        c.path(edge[1:] if c is a else edge[1:4], color="ink", width=1.2)
        for k in LEVELS:
            c.path(curve(k), color="accent", width=0.9)
        c.axes(0, 1, 0, 1, xlabel=r"\lvert z \rvert", ylabel=r"\lvert w \rvert", xticks=(1,), yticks=(1,), zero="",
               over=0.12)
        c.label((0, 0), "0", pos="below left", size="footnotesize", gap=2.6)
    a.caption, b.caption = "the ball", "the bidisc"
