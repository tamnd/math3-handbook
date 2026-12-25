"""C8, Chapter 4, fig:sosc-chain. The normal frequencies of the chain with fixed ends for n = 5 and n = 20.

The dots are computed by the reduction of alg:sosc-normal-modes. The program asserts that they lie on 2 sin(pi x/2) at
x = j/(n + 1), within 1e-12.
"""

import math

import numpy as np
from sosckit import chain, modes

from mhb.figlib import figure, style

PTS = {}
for n in (5, 20):
    lam, _ = modes(*chain(n))
    x = np.arange(1, n + 1) / (n + 1)
    assert np.max(np.abs(np.sqrt(lam) - 2 * np.sin(math.pi * x / 2))) < 1e-12
    PTS[n] = list(zip(x.tolist(), np.sqrt(lam).tolist()))

ALT = ("A curve that rises from the origin and bends to the height 2 at x = 1. Twenty small dots and five large dots lie "
       "on it, at equal steps in x.")


@figure("c8-sosc-chain", size=(4.5, 2.6), aspect="auto", alt=ALT)
def chart(c):
    c.view(-0.09, 1.16, -0.3, 2.45)
    c.axes(0, 1.06, 0, 2.15, xlabel="x", ylabel=r"\nu", xticks=(0.5, 1), yticks=(1, 2), zero="0", over=0)
    c.segment((0, 2), (1, 2), color="muted", width=style.CTRL, dash="dashed")
    c.path([(u, 2 * math.sin(math.pi * u / 2)) for u in np.linspace(0, 1, 120)], color="ink", width=style.CTRL)
    for p in PTS[20]:
        c.point(p, color="series1", r=1.7)
    for p in PTS[5]:
        c.point(p, color="series2", r=3.2)
    c.point((0.62, 0.75), color="series2", r=3.2)
    c.label((0.65, 0.75), "n = 5", pos="right", gap=2, size="footnotesize")
    c.point((0.62, 0.45), color="series1", r=1.7)
    c.label((0.65, 0.45), "n = 20", pos="right", gap=2, size="footnotesize")
