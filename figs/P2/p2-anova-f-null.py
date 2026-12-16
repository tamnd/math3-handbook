"""P2, Chapter 11, fig:anova-f-null (02-anova-sums-of-squares.md). Simulated F statistics against the F(3, 16) density.

The program draws 20000 data sets of four groups of 5 standard normal values (seed 11), computes F for each, and
plots the histogram as a density with the F(3, 16) density. It checks the point F_{3,16,0.05} = 3.239 and that the
share of the simulated values beyond it rounds to 5.0 percent.
"""

import numpy as np
from anovakit import fpdf, fupper

from mhb.figlib import FULL, figure, style

RUNS, K, N = 20000, 4, 5
rng = np.random.default_rng(11)
Y = rng.standard_normal((RUNS, K, N))
M = Y.mean(axis=2)
SSB = N * ((M - M.mean(axis=1, keepdims=True)) ** 2).sum(axis=1)
SSW = ((Y - M[:, :, None]) ** 2).sum(axis=(1, 2))
F = (SSB / (K - 1)) / (SSW / (K * N - K))
CRIT = fupper(0.05, 3, 16)
TAIL = (F > CRIT).mean()
assert abs(CRIT - 3.239) < 5e-4
assert round(TAIL, 3) == 0.050, TAIL
print(f"tail share {TAIL:.4f}")

ALT = ("A histogram of 20000 simulated F values from 0 to 6, high near 0.3 and falling to the right, with the F(3, 16) "
       "density drawn over it. The bars and the curve agree. The tail beyond 3.239 is shaded and holds 5 percent of "
       "the values.")


@figure("p2-anova-f-null", size=(FULL, 2.0), aspect="auto", alt=ALT)
def fnull(c):
    w = 0.2
    edges = np.arange(0, 6.01, w)
    h, _ = np.histogram(F, bins=edges)
    d = h / (RUNS * w)
    c.axes(0, 6.2, 0, 0.75, xlabel="F", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.2, 0.4, 0.6], zero="0")
    for x0, x1, hgt in zip(edges, edges[1:], d):
        col = "accent" if x0 >= CRIT - 1e-9 else "muted"
        c.region([(x0, 0), (x1, 0), (x1, hgt), (x0, hgt)], color=col, k=0.75, edge=col, width=style.CTRL)
    tail = [(CRIT, 0)] + [(x, fpdf(x, 3, 16)) for x in np.linspace(CRIT, 6, 40)] + [(6, 0)]
    c.region(tail, color="accent", k=0.55)
    c.function(lambda x: fpdf(x, 3, 16), 0.02, 6, color="ink", width=style.CURVE)
    c.segment((CRIT, 0), (CRIT, 0.42), color="ink", width=style.CTRL, dash="dashed")
    c.label((CRIT, 0.42), r"F_{3,16,0.05} = 3.239", pos="above", size="scriptsize")
    c.label((4.6, 0.12), r"5.0\%", pos="above", size="scriptsize", color="accent")
