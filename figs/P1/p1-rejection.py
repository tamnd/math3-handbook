"""P1, Chapter 13, fig:rejection. Rejection sampling of the Beta(2, 4) density f(x) = 20 x (1 - x)^3 from the
uniform density on [0, 1], with the envelope M g = 2.109375, the largest value of f, at x = 1/4.

Each proposal is a point (Y, V M) with Y and V uniform, from numpy's default generator with the seed 13. A point under
the curve f is accepted (filled), a point above it is rejected (hollow). The accepted points are uniform under the
curve, so their first coordinates have the density f. The program checks the numbers of the caption: 600 proposals,
of which 279 are accepted, near the expected 600 / M = 284.4. Panel (b) is the histogram of the accepted values of
10^4 proposals, scaled to a density, against f.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

M = 2.109375
RNG = np.random.default_rng(13)


def f(x):
    return 20 * x * (1 - x) ** 3


assert abs(f(0.25) - M) < 1e-12
PTS = RNG.random((600, 2)) * [1, M]
ACC = PTS[:, 1] <= f(PTS[:, 0])
assert ACC.sum() == 279, ACC.sum()
BIG = RNG.random((10_000, 2)) * [1, M]
KEEP = BIG[BIG[:, 1] <= f(BIG[:, 0]), 0]
W = 0.05
EDGES = np.arange(0, 1 + W / 2, W)
HIST = np.histogram(KEEP, bins=EDGES)[0] / (len(KEEP) * W)
assert abs(len(KEEP) / 10_000 - 1 / M) < 0.015

ALT = ("Two panels. (a) A box of height about 2.1 over [0, 1] with a hump-shaped curve inside it that peaks at x = "
       "1/4 and touches the top of the box. Filled dots fill the area under the curve; hollow dots are above it. "
       "(b) A histogram of the accepted values, which follows the same hump-shaped curve.")


@figure("p1-rejection", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def rejection(a, b):
    for c in (a, b):
        c.axes(0, 1.05, 0, 2.3, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1, 2], origin=(0, 0), zero="",
               over=0.0)
    a.path([(0, M), (1, M), (1, 0)], color="muted", width=style.CTRL, dash="dashed")
    for (x, y), ok in zip(PTS, ACC):
        a.point((x, y), color="accent" if ok else "muted", hollow=not ok, r=0.8)
    a.function(f, 0, 1, color="ink", width=style.CURVE)
    a.label((1, M), r"M", pos="right", size="footnotesize")
    a.caption = r"279 of 600 proposals accepted"
    for lo, h in zip(EDGES, HIST):
        b.polygon([(lo, 0), (lo + W, 0), (lo + W, h), (lo, h)], fill="light", color="muted", width=style.CONSTR)
    b.function(f, 0, 1, color="accent", width=style.CURVE)
    b.caption = rf"{len(KEEP)} accepted values and $f$"
