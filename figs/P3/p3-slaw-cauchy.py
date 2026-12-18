"""P3, Chapter 4, fig:slaw-cauchy. Running means of normal and of Cauchy variables.

For the seeds 1 to 5 of numpy's default generator, 10^5 standard normal values (panel a) and 10^5 standard Cauchy
values tan(pi (U - 1/2)) (panel b). Each path is the running mean S_n / n on a grid of 201 values of log10 n. Panel
(b) is clipped at +-10. The program checks that the normal means at n = 10^5 are below 0.02 in size, and that the
largest Cauchy mean in size after n = 100 is above 0.5 on at least one path.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 10 ** 5
GRID = np.array(sorted({int(round(10 ** (e / 40))) for e in range(201)}))
NORM, CAUCHY = [], []
for seed in range(1, 6):
    rng = np.random.default_rng(seed)
    z = np.cumsum(rng.standard_normal(N))[GRID - 1] / GRID
    c = np.cumsum(np.tan(np.pi * (rng.random(N) - 0.5)))[GRID - 1] / GRID
    NORM.append(z)
    CAUCHY.append(c)
assert all(abs(z[-1]) < 0.02 for z in NORM)
assert max(float(np.max(np.abs(c[GRID > 100]))) for c in CAUCHY) > 0.5
LX = np.log10(GRID)
CLIP = 10.0
ZM = math.ceil(max(float(np.max(np.abs(z))) for z in NORM))

ALT = ("Two panels against log10 n from 0 to 5. (a) Five running means of normal variables close in on 0. "
       "(b) Five running means of Cauchy variables, on a scale clipped at minus 10 and 10: they jump at single "
       "large values and keep wandering up to the right edge.")


def clip(pts):
    return [(float(x), max(-CLIP, min(CLIP, float(y)))) for x, y in pts]


@figure("p3-slaw-cauchy", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def cauchy(a, b):
    a.axes(0, 5.2, -ZM, ZM, xlabel=r"\log_{10} n", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[-ZM, 0, ZM],
           origin=(0, -ZM), over=0.45)
    for z in NORM:
        a.curve(list(zip(LX, z)), color="series1", width=0.6)
    a.caption = "normal"
    b.axes(0, 5.2, -CLIP, CLIP, xlabel=r"\log_{10} n", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[-10, -5, 0, 5, 10],
           origin=(0, -CLIP), over=0.45)
    for c in CAUCHY:
        b.curve(clip(zip(LX, c)), color="series2", width=0.6)
    b.caption = r"Cauchy, clipped at $\pm 10$"
