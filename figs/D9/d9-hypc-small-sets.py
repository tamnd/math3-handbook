"""D9, Chapter 6, fig:hypc-small-sets. For a subcube A of codimension 10, so alpha = 2^-10, the base-2 logarithm of
Stab_rho[1_A] = ((1 + rho)/4)^10 (solid) and of the bound alpha^(2/(1 + rho)) (dashed), for 0 <= rho <= 1.

The program checks that the bound is never below the true value, that the two curves meet at rho = 0 and rho = 1,
that the largest ratio is near 1.816 at rho = 2 ln 2 - 1, close to 0.386, and the two values 5.50e-5 and 9.69e-5
at rho = 1/2.
"""

import math

from mhb.figlib import figure, style

D = 10


def stab(r):
    return ((1 + r) / 4) ** D


def bound(r):
    return 2.0 ** (-2 * D / (1 + r))


GRID = [i / 400 for i in range(401)]
assert all(bound(r) >= stab(r) * (1 - 1e-12) for r in GRID)
assert abs(stab(0) - bound(0)) < 1e-15 and abs(stab(1) - bound(1)) < 1e-15
best = max(GRID, key=lambda r: bound(r) / stab(r))
assert abs(best - (2 * math.log(2) - 1)) < 0.003
assert abs(bound(best) / stab(best) - 1.816) < 0.001
assert abs(stab(0.5) - 5.50e-5) < 0.005e-5 and abs(bound(0.5) - 9.69e-5) < 0.005e-5

ALT = ("Two increasing curves against rho from 0 to 1, on a scale of base-2 logarithms from -20 to -10. The solid "
       "curve is the noise stability of a subcube of codimension 10, and the dashed curve is the bound from small-set "
       "expansion. They meet at both ends, and in between the dashed curve lies a little above the solid one.")


@figure("d9-hypc-small-sets", size=(3.8, 2.5), aspect="auto", alt=ALT)
def small_sets(c):
    c.axes(0, 1, -20, -10, xlabel=r"\rho", ylabel=r"\log_2", xticks=[0, 0.25, 0.5, 0.75, 1],
           yticks=[-20, -18, -16, -14, -12, -10], over=0.08, origin=(0, -20), zero="")
    c.curve([(r, math.log2(stab(r))) for r in GRID], color="series1", width=style.CURVE)
    c.curve([(r, math.log2(bound(r))) for r in GRID], color="series2", width=style.CURVE, dash="dashed")
    c.label((0.62, math.log2(bound(0.62)) + 0.5), r"\alpha^{2/(1+\rho)}", pos="above left", size="footnotesize",
            halo=True)
    c.label((0.62, math.log2(stab(0.62)) - 0.5), r"\operatorname{Stab}_\rho[1_A]", pos="below right",
            size="footnotesize", halo=True)
