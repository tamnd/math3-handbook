"""T3, Chapter 2, fig:anzf-hardy-z. Hardy's function Z(t) for 0 <= t <= 50 with its ten zeros.

The program checks Z(0) = zeta(1/2) = -1.4604 and the ten zeros of Section 2.9 to six decimal places."""

import numpy as np

from mhb.figlib import FULL, figure

from _anzf import hardy, zeros

G = zeros(0, 50)
WANT = [14.134725, 21.022040, 25.010858, 30.424876, 32.935062, 37.586178, 40.918719, 43.327073, 48.005151, 49.773832]
assert len(G) == 10 and np.abs(G - WANT).max() < 6e-7
assert abs(hardy([0])[0] + 1.4603545) < 1e-6
T = np.linspace(0, 50, 1001)

ALT = ("A curve for t from 0 to 50. It starts at -1.46, rises to about -0.5 and falls a little, and crosses the axis for the first time "
       "near 14.1. After that it oscillates with growing height, up to about 3.5, and crosses the axis at ten marked points.")


@figure("t3-anzf-hardy-z", size=(FULL, 2.1), aspect="auto", alt=ALT)
def hardy_z(c):
    v = hardy(T)
    c.axes(0, 50, -3.5, 4, xlabel="t", ylabel="Z(t)", xticks=[10, 20, 30, 40, 50], yticks=[-2, 2], over=1.2, zero="",
           bare=("x10", "x20", "x30", "x40", "x50"))
    for x in (10, 20, 30, 40, 50):
        c.label((x, -3.5), str(x), pos="below", size="footnotesize")
        c.construction((x, -3.5), (x, 0), dash="dotted")
    c.curve(list(zip(T, v)), color="series1", width=1.1)
    for g in G:
        c.point((g, 0), color="series2", r=1.7)
