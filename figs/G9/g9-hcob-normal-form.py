"""G9, Chapter 9, fig:hcob-normal-form. The two feet of a 1-handle in the surface N and the arc of the attaching circle.

The plane map F(x, y) = (x, y + s(x)) with s(x) = 0.55 (1 - x^2) sin(pi x) for |x| <= 1 and 0 else carries the straight model to the
picture. In the model the feet are the discs of radius 1 around (-2, 0) and (2, 0), the arc is |x| <= 1, and K is the ellipse
4 x^2/25 + (y/0.5)^2 <= 1. The program checks that s has the derivative 0 at 1 and that K meets each foot but does not cover it.
"""

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def s(x):
    return np.where(np.abs(x) <= 1, 0.55 * (1 - x * x) * np.sin(np.pi * x), 0)


def F(x, y):
    return np.stack([x, y + s(x)], axis=-1)


assert abs(s(np.array(1 - 1e-4))) < 1e-6 and abs(s(np.array(0.5))) > 0.3
T = np.linspace(0, 2 * np.pi, 181)
K = F(2.5 * np.cos(T), 0.5 * np.sin(T))
assert 2 < K[:, 0].max() < 3 and np.abs(K[:, 1]).max() < 1

ALT = ("Two panels with two round discs in a rectangle. In the first a wavy arc joins the nearest points of the two "
       "discs. In the second the arc goes on to the centres of the discs, and a region K with a dashed edge, which "
       "follows the arc from disc to disc, contains it.")


def draw(ax, step):
    ax.view(-3.35, 3.35, -1.45, 1.6)
    ax.region([(-3.3, -1.4), (3.3, -1.4), (3.3, 1.55), (-3.3, 1.55)], color="muted", k=0.93)
    for c in (-2, 2):
        ax.circle((c, 0), 1.0, color="series1", width=1.1, fill=tint("series1", 0.78))
    x = np.linspace(-1, 1, 81)
    if step:
        ax.path(K, color="ink", width=0.9, dash="dashed", closed=True, fill=tint("series2", 0.8))
        for c in (-2, 2):
            ax.circle((c, 0), 1.0, color="series1", width=1.1)
        for c in (-1, 1):
            ax.segment((c, 0), (2 * c, 0), color="series2", width=1.7)
            ax.point((2 * c, 0), r=2.2)
        ax.label((-2, 0), "d(-2)", pos="below", gap=11)
        ax.label((2, 0), "d(2)", pos="below", gap=11)
        ax.label((-0.12, 0.62), "K", pos="left", gap=2)
    else:
        for c in (-1, 1):
            ax.point((c, 0), color="series2", r=2.0)
            ax.label((2 * c, 0), "h", pos="center", color="series1")
        ax.label((0.5, float(s(np.array(0.5)))), "S", pos="above", color="series2", gap=3)
    ax.path(F(x, 0 * x), color="series2", width=1.7)
    ax.label((-3.2, 1.3), "N", pos="right", gap=0)


@figure("g9-hcob-normal-form", size=(FULL, 1.45), panels=2, share=True, alt=ALT)
def normal_form(a, b):
    draw(a, 0)
    draw(b, 1)
