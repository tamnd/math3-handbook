"""P3, Chapter 13, fig:brown-exit. Brownian paths leaving an interval.

numpy seed 9. Panel (a) draws 8 paths on a grid of mesh 1/2000 from 0 until they leave (-1, 2), in one colour when
they leave at 2 and in another when they leave at -1. Panel (b) sets a = 1 and, for b = 0.5, 1, ..., 4, runs 4000 grid
paths of mesh 1/400 and draws the fraction that leave at -a as a dot against b/(a + b). The program checks that each
dot is within 0.035 of the curve.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(9)


def one(a, b, h):
    x, pts, t = 0.0, [(0.0, 0.0)], 0.0
    while -a < x < b:
        x += np.sqrt(h) * rng.standard_normal()
        t += h
        pts.append((t, x))
    return pts


PATHS = [one(1, 2, 1 / 2000) for _ in range(8)]


def left_fraction(a, b, h, reps):
    x = np.zeros(reps)
    alive = np.ones(reps, bool)
    while alive.any():
        x[alive] += np.sqrt(h) * rng.standard_normal(int(alive.sum()))
        alive &= (x > -a) & (x < b)
    return float(np.mean(x <= -a))


BS = np.arange(0.5, 4.01, 0.5)
FR = [left_fraction(1, b, 1 / 400, 4000) for b in BS]
for b, f in zip(BS, FR):
    assert abs(f - b / (1 + b)) < 0.035
TMAX = max(p[-1][0] for p in PATHS)

ALT = ("Two panels. (a) Eight rough paths from the origin between two dashed lines at -1 and 2; each stops where it "
       "first meets a line, some at the top and some at the bottom. (b) Dots for the share of paths that leave at -1, "
       "rising with b, lying on a smooth increasing curve.")


@figure("p3-brown-exit", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def exit_(a, b):
    a.axes(0, TMAX, -1.2, 2.2, xlabel="t", ylabel="", xticks=None, yticks=[-1, 0, 1, 2], origin=(0, -1.2),
           over=0.06 * TMAX)
    a.path([(0, 0), (TMAX, 0)], color="light", width=0.4)
    a.helper((0, 2), (TMAX, 2))
    a.helper((0, -1), (TMAX, -1))
    for p in PATHS:
        col = "series1" if p[-1][1] >= 2 else "series2"
        a.curve(p[::10] + [p[-1]], color=col, width=0.5)
    a.caption = r"paths until they leave $(-1, 2)$"
    b.axes(0, 4.2, 0, 1, xlabel="b", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1], over=0.1)
    b.function(lambda x: x / (1 + x), 0, 4.2, color="series2", width=0.9)
    for x, f in zip(BS, FR):
        b.point((float(x), f), color="series1", r=1.3)
    b.caption = r"$\mathbb{P}(B_\tau = -1)$ against $b/(1+b)$"
