"""N10, Chapter 1, fig:orb-lift. A circle map of degree 2 and its lift.

The lift is F(x) = 2x + 0.12 sin(2 pi x), with F(x + 1) = F(x) + 2 and F'(x) = 2 + 0.24 pi cos(2 pi x) > 0, drawn on
[0, 2] in panel (a) with the lines y = k. Panel (b) is the circle map f(x) = F(x) mod 1 on [0, 1), whose graph has
two increasing branches. The program checks F(x + 1) = F(x) + 2 at 201 points, that F' > 0, and that the branches of
f break where F crosses 1, at the one x in (0, 1) with F(x) = 1 (x = 0.5 by symmetry).
"""

import math

from n10kit import draw_graph

from mhb.figlib import FULL, figure, style

EPS = 0.12


def F(x):
    return 2 * x + EPS * math.sin(2 * math.pi * x)


xs = [k / 100 for k in range(201)]
assert max(abs(F(x + 1) - F(x) - 2) for x in xs) < 1e-12
assert 2 - EPS * 2 * math.pi > 0
assert abs(F(0.5) - 1) < 1e-15


def f(x):
    return F(x) % 1


ALT = ("Two panels. Left: an increasing wavy curve from (0, 0) to (2, 4), close to the line y = 2x, with dashed "
       "horizontal lines at heights 1, 2 and 3; the part over [1, 2] is the part over [0, 1] moved up by 2. Right: "
       "the square [0, 1) with two increasing wavy branches, from (0, 0) to (1/2, 1) and from (1/2, 0) to (1, 1).")


@figure("n10-orb-lift", size=(FULL, 2.3), panels=2, share=False, aspect="auto", ratios=(1.2, 1.0), alt=ALT)
def lift(a, b):
    a.view(-0.15, 2.3, -0.25, 4.4)
    a.axes(0, 2, 0, 4, xlabel="x", ylabel="F(x)", xticks=[1, 2], yticks=[1, 2, 3, 4], over=0.12)
    for k in (1, 2, 3):
        a.path([(0, k), (2, k)], color="light", width=style.GRID, dash="dashed")
    draw_graph(a, F, 0, 2, ylo=0, yhi=4)
    a.path([(1, F(1)), (1, 0)], color="muted", width=style.CTRL, dash="dashed")
    a.caption = "the lift $F$"
    b.view(-0.1, 1.15, -0.1, 1.15)
    b.axes(0, 1, 0, 1, xlabel="x", ylabel="f(x)", xticks=[0.5, 1], yticks=[1], over=0.05)
    draw_graph(b, f, 0, 0.4999, n=200, ylo=0, yhi=1)
    draw_graph(b, f, 0.5001, 0.9999, n=200, ylo=0, yhi=1)
    b.caption = "the circle map $f$"
