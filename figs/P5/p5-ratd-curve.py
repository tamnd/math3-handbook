"""P5, Chapter 11, fig:ratd-curve. The rate distortion function of three coins, for the share of errors.

A coin with the chance p of heads has R(D) = h(p) - h(D) for D from 0 to p. The program checks the numbers of the text
and that each curve is convex and falls.
"""

import numpy as np

from mhb.figlib import FULL, figure


def h(a):
    a = np.clip(np.asarray(a, float), 1e-300, 1 - 1e-16)
    return -a * np.log2(a) - (1 - a) * np.log2(1 - a)


COINS = (0.5, 0.2, 0.1)
CURVES = {}
for p in COINS:
    d = p * np.linspace(0, 1, 161) ** 2
    CURVES[p] = (d, h(p) - h(d))
    slope = np.diff(CURVES[p][1]) / np.diff(d)
    assert (slope < 0).all() and (np.diff(slope) > 0).all()
    assert abs(CURVES[p][1][0] - h(p)) < 1e-9 and abs(CURVES[p][1][-1]) < 1e-9
assert np.allclose([h(0.1), h(0.2), h(0.2) - h(0.1), 1 - h(0.1)], [0.469, 0.7219, 0.2529, 0.531], atol=5e-5)

ALT = ("Three falling curves over D from 0 to 0.5. The curve of the coin with the chance 0.5 starts at the height 1 and "
       "ends at D = 0.5. The curve for 0.2 starts at 0.722 and ends at D = 0.2. The curve for 0.1 starts at 0.469 and "
       "ends at D = 0.1. All three are steep at the start and become flatter.")


@figure("p5-ratd-curve", size=(FULL, 2.5), aspect="auto", alt=ALT)
def curve(c):
    c.axes(0, 0.5, 0, 1.05, xlabel="D", ylabel="R(D)", xticks=[0.1, 0.2, 0.3, 0.4, 0.5], yticks=[0.469, 0.722, 1],
           origin=(0, 0), over=0.03, zero="")
    for p, color, place, pos in ((0.5, "accent", (0.12, 1 - h(0.12)), "above right"),
                                 (0.2, "ink", (0.055, h(0.2) - h(0.055)), "above right"),
                                 (0.1, "muted", (0.032, h(0.1) - h(0.032)), "above right")):
        c.curve(list(zip(*CURVES[p])), color=color, width=1.2)
        c.point((p, 0), color=color, r=2)
        c.label(place, str(p), pos=pos, size="footnotesize", gap=4, color=color)
