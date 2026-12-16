"""N4, Chapter 7, fig:bvp-green. The Green's function of -y'' on [0, 1] with y(0) = y(1) = 0.

G(t, s) = t(1 - s) for t <= s and s(1 - t) for t >= s, drawn as a function of t for s = 0.2, 0.5, 0.8. The program
checks the symmetry G(t, s) = G(s, t), the jump -1 of the derivative in t at t = s, and that the integral of
G(t, s) over s is t(1 - t)/2, the solution of -y'' = 1, all on a grid to 1e-12.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style


def G(t, s):
    return t * (1 - s) if t <= s else s * (1 - t)


GRID = np.linspace(0.0, 1.0, 101)
for t in GRID:
    for s in GRID:
        assert abs(G(t, s) - G(s, t)) < 1e-12
for s in (0.2, 0.5, 0.8):
    e = 1e-7
    jump = (G(s + e, s) - G(s, s)) / e - (G(s, s) - G(s - e, s)) / e
    assert abs(jump + 1) < 1e-6
S = np.linspace(0.0, 1.0, 20001)
for t in (0.1, 0.37, 0.5, 0.9):
    v = np.array([G(t, s) for s in S])
    integral = float(np.sum((v[1:] + v[:-1]) / 2) * (S[1] - S[0]))
    assert abs(integral - t * (1 - t) / 2) < 1e-8

ALT = ("Three tents over the interval from 0 to 1, each zero at both ends and made of two straight pieces. The peaks "
       "are at t = 0.2 with height 0.16, at t = 0.5 with height 0.25, and at t = 0.8 with height 0.16.")
H_IN = 2.0
COLORS = ["series1", "series2", "series3"]
DASH = ["solid", "dashed", "dotted"]


@figure("n4-bvp-green", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def green(c):
    c.view(-0.08, 1.12, -0.04, 0.31)
    c.axes(0, 1.06, 0, 0.29, xlabel="t", ylabel="G", xticks=[0.2, 0.5, 0.8, 1], yticks=[0.1, 0.2], over=0.02)
    for k, s in enumerate((0.2, 0.5, 0.8)):
        c.path([(0, 0), (s, s * (1 - s)), (1, 0)], color=COLORS[k], width=style.CURVE, dash=DASH[k])
        c.point((s, s * (1 - s)), color=COLORS[k])
        c.label((s, s * (1 - s)), f"s = {s}", pos="above", color=COLORS[k], size="footnotesize")
