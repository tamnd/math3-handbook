"""G9, Chapter 9, fig:hcob-disc. A Whitney disc between two sheets.

M is a part of the plane z = 0 and N is the curve z = 0.95 (1 - x^2), y = 0. They meet in p = (-1, 0, 0) and q = (1, 0, 0). The arc C
is y = -0.42 (1 - x^2) in M, and the disc D consists of the segments from C to N over the same x. In (b) another strand of N runs
through D. The program checks the points of intersection.
"""

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint

CAM = Camera(-68, 20)


def upper(x):
    return np.array([x, 0 * x, 0.95 * (1 - x * x)]).T


def lower(x):
    return np.array([x, -0.42 * (1 - x * x), 0 * x]).T


assert np.allclose(upper(np.array([-1.0, 1.0])), lower(np.array([-1.0, 1.0])))
HIT = 0.5 * upper(np.array(0.12)) + 0.5 * lower(np.array(0.12))
assert 0.4 < HIT[2] < 0.5
DIR = np.array([0.16, 1.0, 0.10])

ALT = ("Two panels. Each shows a flat sheet M and a curve N that comes up through M at p, makes an arch and goes down through M at q. "
       "The region between the arch and an arc C in M is shaded and has the letter D. In the second panel another strand of N "
       "runs through the shaded region at a marked point.")


def draw(ax, step):
    ax.camera = CAM
    sheet = [(-1.75, -1.3, 0), (1.75, -1.3, 0), (1.75, 0.9, 0), (-1.75, 0.9, 0)]
    for a, b in ((-1.32, -1.0), (1.0, 1.32)):                   # the ends of N below M
        ax.path(upper(np.linspace(a, b, 15)), color="series2", width=1.3)
    ax.path(sheet, color="series1", width=0.9, closed=True, fill=tint("series1", 0.82))
    for a, b in ((-1.32, -1.0), (1.0, 1.32)):
        ax.path(upper(np.linspace(a, b, 15)), color="series2", width=0.9, dash="dashed")
    if step:
        ax.path([HIT, HIT + 1.0 * DIR], color="series2", width=1.3)
    x = np.linspace(-1, 1, 61)
    ax.path(np.concatenate([upper(x), lower(x)[::-1]]), color=None, closed=True, fill=tint("muted", 0.62), opacity=0.9)
    if step:
        ax.path([HIT, HIT + 0.55 * DIR], color="series2", width=0.8, dash="dashed")
        ax.path([HIT - 0.95 * DIR, HIT], color="series2", width=1.3)
        ax.point(HIT, r=2.2)
    ax.path(lower(x), color="series1", width=1.8)
    ax.path(upper(x), color="series2", width=1.8)
    for c, name, pos in ((-1.0, "p", "left"), (1.0, "q", "right")):
        ax.point((c, 0, 0), name, pos=pos, r=2.2, gap=4)
    ax.label(lower(np.array(0.3)), "C", pos="below", color="series1", gap=3)
    ax.label(upper(np.array(-0.3)), "C'", pos="above left", color="series2", gap=3)
    ax.label((-1.4, -0.45, 0), "M", pos="center", color="series1")
    ax.label(upper(np.array(1.32)), "N", pos="right", color="series2", gap=3)
    ax.label(0.5 * (upper(np.array(-0.42)) + lower(np.array(-0.42))), "D", pos="center")


@figure("g9-hcob-disc", size=(FULL, 1.75), panels=2, share=True, alt=ALT)
def disc(a, b):
    draw(a, 0)
    draw(b, 1)
