"""N15, Chapter 10, fig:stei-oka. A continuous section is deformed to a holomorphic one."""

import numpy as np

from mhb.figlib import FULL, figure

L, LO, HI = 6.0, 0.7, 3.3
X = np.linspace(0, L, 241)
KNOTS = [(0, 1.1), (0.7, 1.7), (1.3, 1.2), (2.1, 2.0), (2.8, 1.35), (3.6, 1.9), (4.3, 1.1), (5.1, 1.75), (6, 1.3)]
S0 = np.interp(X, *zip(*KNOTS))
S1 = 2.55 + 0.28 * np.sin(1.1 * X + 0.3)
MID = [(1 - t) * S0 + t * S1 for t in (0.33, 0.66)]
assert np.all(S0 > LO) and np.all(S1 < HI) and np.all(S1 > S0)

ALT = ("A horizontal line X. Over it stand eleven thin vertical lines of the same length. A dashed curve with corners "
       "crosses all of them near the bottom, and a smooth thick curve crosses them near the top. Two thin gray curves "
       "between them have weaker and weaker corners.")


@figure("n15-stei-oka", size=(0.85 * FULL, 2.3), alt=ALT)
def draw(a):
    a.view(-0.4, 7.6, -0.35, 3.6)
    a.path([(-0.2, 0), (L + 0.2, 0)], color="ink", width=1.0)
    a.label((L + 0.2, 0), "X", pos="right", gap=4)
    for x in np.linspace(0, L, 11):
        a.path([(x, LO), (x, HI)], color="muted", width=0.5)
        a.point((x, 0), color="ink", r=1.2)
    for s in MID:
        a.path(np.column_stack([X, s]), color="muted", width=0.9)
    a.path(np.column_stack([X, S0]), color="ink", width=1.2, dash="dashed")
    a.path(np.column_stack([X, S1]), color="accent", width=1.6)
    a.label((L, S0[-1]), r"\sigma_0", pos="right", gap=6)
    a.label((L, S1[-1]), r"\sigma_1", pos="right", color="accent", gap=6)
