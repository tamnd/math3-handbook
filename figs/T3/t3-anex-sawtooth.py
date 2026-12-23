"""T3, Chapter 9, fig:anex-sawtooth. b(x) = {x} - 1/2 and the polynomials of lem:anex-sawtooth below and above it.

The program checks A^- <= b <= A^+ on a fine grid, and the means of the two polynomials."""

from math import pi

import numpy as np

from _anex import sawtooth_bounds
from mhb.figlib import FULL, figure

X = np.linspace(-0.25, 1.25, 601)
F = {}
for K, D in ((5, 5), (10, 20)):
    low, high = sawtooth_bounds(K, D)
    g = np.linspace(0, 1, 20001)[:-1]
    assert (low(g) <= g - 0.5).all() and (high(g) >= g - 0.5).all()
    assert abs(high(g).mean() - 1 / (2 * K) - K / (pi ** 2 * D)) < 1e-9
    F[D] = low(X), high(X)
    print(K, D, high(g).max(), high(g).mean())
SAW = [[(-0.25, 0.25), (0, 0.5)], [(0, -0.5), (1, 0.5)], [(1, -0.5), (1.25, -0.25)]]
ALT = ("Two panels over x from -0.25 to 1.25. A thin black sawtooth rises from -1/2 to 1/2 on each interval between integers and "
       "then jumps down. A solid smooth curve lies above it and a dashed one below it. On the left the curves are flat waves "
       "far from the sawtooth. On the right they are close to it, except near the jumps at 0 and 1.")


@figure("t3-anex-sawtooth", size=(FULL, 2.1), panels=2, aspect="auto", alt=ALT)
def sawtooth(a, b):
    for c, D in ((a, 5), (b, 20)):
        c.axes(-0.33, 1.25, -0.95, 0.95, xlabel="x", ylabel="", xticks=[0, 1], yticks=[-0.5, 0.5],
               yticklabels=[r"-\frac12", r"\frac12"], over=0.08, zero="", origin=(-0.33, -0.95))
        for s in SAW:
            c.curve(s, color="ink", width=0.7)
        c.curve(list(zip(X, F[D][1])), color="series1", width=1.0)
        c.curve(list(zip(X, F[D][0])), color="series2", width=1.0, dash="dashed")
    a.label((0.55, 0.62), "A^+", pos="center", size="footnotesize", color="series1")
    a.label((0.45, -0.62), "A^-", pos="center", size="footnotesize", color="series2")
