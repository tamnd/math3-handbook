"""C5, Chapter 1, fig:dmx-scaling. The entries of the first principal direction of the 342 penguins, from the
covariance of the raw data (left) and from the covariance of the standardized data, the correlation matrix (right).
Each direction has its largest entry positive. The program checks the raw direction (0.0040, -0.0012, 0.0153,
0.9999) with share 99.99 percent, and the standardized direction (0.455, -0.400, 0.576, 0.548) with share 68.84
percent."""

import numpy as np

from _dmx import cov, first_direction, penguins, shares, standardize
from mhb.figlib import WIDE, figure, tint

X, _ = penguins()
V_RAW = first_direction(cov(X))
V_STD = first_direction(cov(standardize(X)))
assert np.allclose(V_RAW, [0.0040, -0.0012, 0.0153, 0.9999], atol=1e-4)
assert np.allclose(V_STD, [0.4553, -0.4003, 0.5760, 0.5484], atol=1e-4)
assert round(shares(cov(X))[0], 2) == 99.99 and round(shares(cov(standardize(X)))[0], 2) == 68.84
SHORT = ["bill L", "bill D", "flipper", "mass"]

ALT = ("Two bar charts of the four entries of the first principal direction, for bill length, bill depth, flipper "
       "length and body mass. Left, raw data: the bar for body mass reaches 1.00 and the other three are near 0. "
       "Right, standardized data: the bars are 0.46, -0.40, 0.58 and 0.55.")


@figure("c5-dmx-scaling", size=(WIDE, 2.0), panels=2, aspect="auto", alt=ALT)
def scaling(a, b):
    for c, v, title in ((a, V_RAW, r"raw data, share 99.99\%"), (b, V_STD, r"standardized, share 68.84\%")):
        c.axes(0, 4.2, -0.6, 1.1, xlabel="", ylabel="", xticks=(), yticks=[-0.5, 0.5, 1.0],
               yticklabels=["-0.5", "0.5", "1"], zero="0", over=0.05)
        for k, w in enumerate(v):
            x0, x1 = 0.35 + k, 0.95 + k
            c.polygon([(x0, 0), (x1, 0), (x1, w), (x0, w)], fill=tint("accent", 0.55), color="accent",
                      width=0.5)
            c.label(((x0 + x1) / 2, w), f"{w:.3f}", pos="above" if w >= 0 else "below",
                    size="scriptsize")
            c.text(((x0 + x1) / 2, -0.72), SHORT[k], size="scriptsize")
        c.text((2.1, 1.3), title, size="footnotesize")
