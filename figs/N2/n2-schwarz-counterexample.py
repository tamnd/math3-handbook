"""N2, Chapter 6, fig:hder-schwarz-counterexample.

Peano's example f(x, y) = x y (x^2 - y^2) / (x^2 + y^2), f(0, 0) = 0. Panel (a) is its graph over |x|, |y| <= 1.
Panel (b) shows the functions f_x(0, y) = -y and f_y(x, 0) = x, whose slopes are the two mixed partial derivatives
at the origin, -1 and 1.

The method: the program computes f_x(0, y) and f_y(x, 0) with central differences at several points and checks
that they are -y and x; then it checks that the slopes of these two functions at 0 are -1 and 1.
"""

import numpy as np

from _surf import Mesh
from mhb.figlib import FULL, figure


def f(x, y):
    r2 = x * x + y * y
    return 0.0 if r2 == 0 else x * y * (x * x - y * y) / r2


D = 1e-6
fx0 = lambda y: (f(D, y) - f(-D, y)) / (2 * D)
fy0 = lambda x: (f(x, D) - f(x, -D)) / (2 * D)
for s in (-0.9, -0.4, 0.3, 0.8):
    assert abs(fx0(s) + s) < 1e-6 and abs(fy0(s) - s) < 1e-6
E = 1e-3
assert abs((fx0(E) - fx0(-E)) / (2 * E) + 1) < 1e-4
assert abs((fy0(E) - fy0(-E)) / (2 * E) - 1) < 1e-4

ALT = ("Left: a gently twisted surface over a square, flat at the centre, with four hills and four valleys that "
       "alternate around the centre. Right: axes with two lines through the origin. The line of f_x(0, y) = -y falls "
       "with slope -1, and the line of f_y(x, 0) = x rises with slope 1.")

N = 12


@figure("n2-schwarz-counterexample", size=(FULL, 2.2), panels=2, view=(35, 28), alt=ALT)
def schwarz_counterexample(a, b):
    mesh = Mesh(a)
    mesh.axes((1.5, 1.5, 1.4))
    g = np.linspace(-1, 1, N + 1)
    for i in range(N):
        for j in range(N):
            quad = [(g[i], g[j]), (g[i + 1], g[j]), (g[i + 1], g[j + 1]), (g[i], g[j + 1])]
            mesh.cell([(x, y, f(x, y)) for x, y in quad], fill="accent", k=0.55, opacity=0.9, width=0.3)
    mesh.draw()
    a.caption = "the graph of $f$"
    b.axes(-1, 1, -1, 1, xlabel="s", ylabel="", xticks=(-1, 1), yticks=(-1, 1), zero="")
    b.label((0, 0), "0", pos=-162, size="footnotesize", gap=8)
    b.function(lambda s: -s, -1, 1, color="ink", width=1.0)
    b.function(lambda s: s, -1, 1, color="accent", width=1.0)
    b.label((-0.4, 0.4), "f_x(0, s) = -s", pos="below left", size="footnotesize")
    b.label((0.4, 0.4), "f_y(s, 0) = s", pos="below right", color="accent", size="footnotesize")
    b.caption = "slopes $-1$ and $1$"
