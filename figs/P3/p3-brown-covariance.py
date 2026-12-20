"""P3, Chapter 13, fig:brown-covariance. The covariance min(s, t) of Brownian motion.

numpy seed 2. Panel (a) shades the square [0, 1]^2 by the value of min(s, t) on a grid of 16 by 16 cells, darker for
larger values, with the level lines min(s, t) = 1/4, 1/2, 3/4. Panel (b) draws t -> min(s, t) for s = 1/4, 1/2, 3/4,
with dots for the sample covariances of 20 000 rescaled walks of 64 steps at t = k/8. The program checks that each dot
is within 0.03 of its line.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(2)
W = np.concatenate([np.zeros((20000, 1)), np.cumsum(rng.choice([-1, 1], size=(20000, 64)), axis=1) / 8.0], axis=1)
SS = (0.25, 0.5, 0.75)
TT = np.arange(1, 9) / 8
COV = {s: [float(np.mean(W[:, int(64 * s)] * W[:, int(64 * t)])) for t in TT] for s in SS}
for s in SS:
    assert max(abs(c - min(s, t)) for c, t in zip(COV[s], TT)) < 0.03

ALT = ("Two panels. (a) A unit square shaded from white at the left and bottom edges to dark at the top right "
       "corner, with three L-shaped level lines. (b) Three bent lines that rise with slope one and then stay flat, "
       "bending at t equal to one quarter, one half and three quarters, with dots on each line.")


@figure("p3-brown-covariance", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def covariance(a, b):
    a.axes(0, 1, 0, 1, xlabel="s", ylabel="t", xticks=[0.5, 1], yticks=[0.5, 1], over=0.08)
    m = 16
    for i in range(m):
        for j in range(m):
            v = min(i + 0.5, j + 0.5) / m
            a.region([(i / m, j / m), ((i + 1) / m, j / m), ((i + 1) / m, (j + 1) / m), (i / m, (j + 1) / m)],
                     color="ink", k=1 - 0.6 * v)
    for c in SS:
        a.path([(c, 1), (c, c), (1, c)], color="ink", width=0.5)
        a.label((c, c), rf"{c:g}", pos="below left", size="footnotesize")
    a.caption = r"shades of $\min(s,t)$"
    b.axes(0, 1, 0, 0.8, xlabel="t", ylabel="", xticks=[0.25, 0.5, 0.75, 1], yticks=[0.25, 0.5, 0.75], over=0.08)
    for k, s in enumerate(SS):
        col = f"series{k + 1}"
        b.curve([(0, 0), (s, s), (1, s)], color=col, width=0.9)
        for t, c in zip(TT, COV[s]):
            b.point((float(t), c), color=col, r=1.3)
        b.label((1, s), rf"s = {s:g}", pos="right", color=col, size="footnotesize")
    b.caption = r"$t \mapsto \min(s,t)$ and sample covariances"
