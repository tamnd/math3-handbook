"""C4, Chapter 4, fig:ldual-saddle. Level curves of the Lagrange function near its saddle point.

The Lagrange function of "minimize x^2 + 1 subject to (x - 2)(x - 4) <= 0" is L(x, lam) = x^2 + 1 + lam (x - 2)(x - 4).
For x != 2, 4 the level curve L = c is the graph lam = (c - x^2 - 1) / ((x - 2)(x - 4)). For c = 5 this is
lam = (x + 2)/(4 - x), and the line x = 2 is also on it. The program checks these formulas, the saddle inequalities
L(2, lam) = 5 <= L(x, 2) = 3(x - 2)^2 + 5 on a grid, and that L(x, 2) - 5 = 3(x - 2)^2."""

import numpy as np

from mhb.figlib import WIDE, figure

X0, X1, LMAX = 0.0, 3.6, 5.0
LEVELS = (3, 4, 5, 6, 7)


def L(x, lam):
    return x * x + 1 + lam * (x - 2) * (x - 4)


def level(c):
    return lambda x: (c - x * x - 1) / ((x - 2) * (x - 4))


for x in np.linspace(X0, X1, 181):
    for lam in np.linspace(0, LMAX, 51):
        assert L(2, lam) == 5 <= L(x, 2) + 1e-12
    assert abs(L(x, 2) - 5 - 3 * (x - 2) ** 2) < 1e-12
    if abs(x - 2) > 1e-6:
        assert abs(level(5)(x) - (x + 2) / (4 - x)) < 1e-9
        for c in LEVELS:
            assert abs(L(x, level(c)(x)) - c) < 1e-9
assert level(5)(2.0001) - 2 < 1e-3

ALT = ("Axes x and lambda. Level curves of the Lagrange function. The level 5, in the accent colour, is the vertical "
       "line x = 2 together with a curve that rises from lambda = 0.5 at x = 0 to lambda = 2 at x = 2 and on. They "
       "cross at the saddle point (2, 2). The levels 3 and 4 lie in the left and right sectors between them, and the "
       "levels 6 and 7 in the upper and lower sectors. A dashed horizontal line at lambda = 2 passes through the "
       "saddle point.")


@figure("c4-ldual-saddle", size=(WIDE, 3.0), aspect="auto", alt=ALT)
def saddle(c):
    c.view(X0 - 0.4, X1 + 0.5, -0.5, LMAX + 0.6)
    c.axes(X0, X1, 0, LMAX, xlabel="x", ylabel="\\lambda", xticks=[1, 2, 3], yticks=[1, 2, 3, 4])
    c.segment((X0, 2), (X1, 2), color="muted", width=0.5, dash="dashed")
    for k in LEVELS:
        if k == 5:
            continue
        c.function(level(k), X0, 1.999, n=400, ymax=3 * LMAX, color="ink", width=0.6)
        c.function(level(k), 2.001, X1, n=400, ymax=3 * LMAX, color="ink", width=0.6)
    c.function(level(5), X0, X1, n=400)
    c.segment((2, 0), (2, LMAX), color="accent", width=1.2)
    c.point((2, 2), label="(2, 2)", pos="below right", size="footnotesize")
    for k, (x, pos) in {3: (0.6, "left"), 4: (1.0, "above"), 6: (3.3, "right"), 7: (3.3, "right")}.items():
        c.label((x, level(k)(x)), f"{k}", pos=pos, size="scriptsize", color="muted")
    c.label((3.3, level(5)(3.3)), "5", pos="right", size="scriptsize", color="accent")
