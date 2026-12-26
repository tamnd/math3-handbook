"""P7, Chapter 3, fig:unbi-van-trees. (a) The cosine prior on [-m, m] for m = 1, 3, 5. (b) The van Trees bound
m^2/(m^2 + pi^2) for the largest risk over |theta| <= m, the largest risk m^2/(1 + m^2) of the best rule cX, and the
risk 1 of X. The program checks the information pi^2/m^2 of the prior and the numbers of the text.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def prior(m, t):
    return math.cos(math.pi * t / (2 * m)) ** 2 / m


def bound(m):
    return m * m / (m * m + math.pi**2)


for m, want in ((1, 0.092), (3, 0.477), (5, 0.717), (10, 0.910)):
    t = (np.arange(20000) + 0.5) * 2 * m / 20000 - m
    w = np.cos(np.pi * t / (2 * m)) ** 2 / m
    slope = -np.pi / (2 * m * m) * np.sin(np.pi * t / m)
    assert abs(np.sum(w) * 2 * m / 20000 - 1) < 1e-9
    assert abs(np.sum(slope**2 / w) * 2 * m / 20000 - math.pi**2 / m**2) < 1e-6 and abs(bound(m) - want) < 5e-4

ALT = ("(a) Three bells with the center 0 that reach 0 at their ends. The one for m = 1 has the height 1 and the width 2, "
       "the one for m = 3 the height 1/3, and the one for m = 5 the height 1/5. (b) Two increasing curves over m from 0 to "
       "12 under a gray horizontal line at 1. The dashed curve rises quickly and is near 1 from m = 4 on. The solid curve "
       "is lower, with dots at m = 1, 3, 5 and 10, and it is above 0.9 at m = 10.")


@figure("p7-unbi-van-trees", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def trees(a, b):
    a.axes(-5.5, 5.5, 0, 1.1, xlabel="\\theta", ylabel="", xticks=[-5, -3, -1, 1, 3, 5], yticks=[0.5, 1], over=0.05,
           zero="")
    for m, col, width in ((5, "muted", 1.2), (3, "ink", 1.2), (1, "accent", 1.4)):
        a.curve([(float(t), prior(m, float(t))) for t in np.linspace(-m, m, 121)], color=col, width=width)
    a.label((0.6, 0.72), "m = 1", pos="right", color="accent", size="footnotesize")
    a.label((1.3, 0.27), "m = 3", pos="above right", size="footnotesize")
    a.label((3.3, 0.08), "m = 5", pos="above right", color="muted", size="footnotesize")
    a.caption = "cosine priors"
    b.axes(0, 12, 0, 1.1, xlabel="m", ylabel="", xticks=[1, 3, 5, 10], yticks=[0.5, 1], over=0.05)
    b.segment((0, 1), (12, 1), color="muted", width=1.0)
    b.curve([(float(m), float(m * m / (1 + m * m))) for m in np.linspace(0, 12, 161)], color="ink", dash="dashed",
            width=1.0)
    b.curve([(float(m), bound(float(m))) for m in np.linspace(0, 12, 161)], color="ink", width=1.4)
    for m in (1, 3, 5, 10):
        b.point((m, bound(m)), color="ink", r=2.0)
    b.label((5.2, 0.66), "\\frac{m^2}{m^2 + \\pi^2}", pos="below right", size="footnotesize")
    b.caption = "bound and risks"
