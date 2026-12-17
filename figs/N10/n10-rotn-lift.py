"""N10, Chapter 6, fig:rotn-lift. A circle homeomorphism and its lift: F(x) = x + 0.2 + 0.1 sin 2 pi x.

Panel (a) is F on [0, 2] with the dashed diagonal, panel (b) the circle map F(x) mod 1 on [0, 1). The program checks
F(x + 1) = F(x) + 1 at 201 points, that F' >= 1 - 0.2 pi = 0.37 > 0, that the displacement F(x) - x lies in
[0.1, 0.3], and finds the one x in (0, 1) with F(x) = 1 by bisection, x = 0.8720, where f jumps from 1 to 0.
"""

import math

from n10kit import draw_graph

from mhb.figlib import FULL, figure, style


def F(x):
    return x + 0.2 + 0.1 * math.sin(2 * math.pi * x)


xs = [k / 100 for k in range(201)]
assert max(abs(F(x + 1) - F(x) - 1) for x in xs) < 1e-12
assert min(1 + 0.2 * math.pi * math.cos(2 * math.pi * x) for x in xs) >= 1 - 0.2 * math.pi - 1e-12
assert abs(1 - 0.2 * math.pi - 0.37) < 0.005
assert all(0.1 - 1e-12 <= F(x) - x <= 0.3 + 1e-12 for x in xs)
lo, hi = 0.0, 1.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if F(mid) < 1 else (lo, mid)
CROSS = lo
assert abs(CROSS - 0.8720) < 5e-5, CROSS
assert all(F(x) < 1 for x in xs if x < CROSS) and all(F(x) > 1 for x in xs if CROSS < x <= 1)

ALT = ("Two panels. Left: an increasing wavy curve from (0, 0.2) to (2, 2.2), a little above the dashed diagonal "
       "everywhere, with the part over [1, 2] equal to the part over [0, 1] moved up by 1. Right: the square "
       "[0, 1) with an increasing wavy branch from (0, 0.2) to about (0.87, 1) and a second short branch from "
       "(0.87, 0) to (1, 0.2).")


@figure("n10-rotn-lift", size=(FULL, 2.3), panels=2, share=False, aspect="auto", ratios=(1.2, 1.0), alt=ALT)
def lift(a, b):
    a.view(-0.15, 2.3, -0.15, 2.45)
    a.axes(0, 2, 0, 2.2, xlabel="x", ylabel="F(x)", xticks=[1, 2], yticks=[1, 2], over=0.12)
    a.path([(0, 0), (2.2, 2.2)], color="muted", width=style.CTRL, dash="dashed")
    for k in (1, 2):
        a.path([(0, k), (2, k)], color="light", width=style.GRID, dash="dashed")
    draw_graph(a, F, 0, 2, ylo=0, yhi=2.3)
    a.caption = "the lift $F$"
    b.view(-0.1, 1.15, -0.1, 1.15)
    b.axes(0, 1, 0, 1, xlabel="x", ylabel="f(x)", xticks=[0.5, 1], yticks=[1], over=0.05)
    draw_graph(b, lambda x: F(x) % 1, 0, CROSS - 1e-6, n=300, ylo=0, yhi=1)
    draw_graph(b, lambda x: F(x) % 1, CROSS + 1e-6, 0.9999, n=60, ylo=0, yhi=1)
    b.path([(CROSS, 0), (CROSS, 1)], color="muted", width=style.CTRL, dash="dashed")
    b.caption = "the circle map $f$"
