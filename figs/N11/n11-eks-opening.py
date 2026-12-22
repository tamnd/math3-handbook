"""N11, Chapter 10, fig:eks-opening. Two solutions of one Dirichlet problem without a derivative term.

The matrix is A(x) = I + 4 x x^T / |x|^2 in dimension 3. (a) The solutions u = 0 and u = |x|^0.6 - 1 on a diameter of the
unit ball. (b) Ellipses with the axes sqrt(eigenvalue) at points of a plane through 0. The program checks the exponent.
"""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

N, B = 3, 4
G = 1 - (N - 1) / (1 + B)
assert abs(G - 0.6) < 1e-12
# A : D^2 |x|^g = |x|^(g-2) g ((1 + B)(g - 1) + N - 1), since the radial eigenvalue is 1 + B and the others are 1
assert abs((1 + B) * (G - 1) + N - 1) < 1e-12
# D^2 u is of the size |x|^(g-2), so it is in L^p near 0 exactly for p (2 - g) < N
P = N / (2 - G)
assert P < N and abs(P - 15 / 7) < 1e-12

ALT = ("(a) Over the interval from -1 to 1, a horizontal line at height 0 and a curve that starts at 0, goes down to -1 "
       "at the center with a cusp there, and comes back to 0. (b) A disk with small ellipses. Each ellipse is "
       "long in the direction of the ray from the center.")


@figure("n11-eks-opening", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", ratios=(1.5, 1), alt=ALT)
def draw(one, two):
    one.axes(-1, 1, -1, 0.15, xlabel="|x|", ylabel="", xticks=[-1, 1], xticklabels=["1", "1"], yticks=[-1], over=0.32)
    xs = [(i / 160) ** 3 for i in range(161)]
    one.segment((-1, 0), (1, 0), color="ink", width=1.8)
    one.path([(-x, x ** G - 1) for x in xs[::-1]] + [(x, x ** G - 1) for x in xs[1:]], color="accent", width=1.4)
    one.label((0.42, 0.42 ** G - 1), r"|x|^{0.6} - 1", pos="below right", color="accent", size="footnotesize")
    one.label((-0.5, 0), "u = 0", pos="above", size="footnotesize")
    two.aspect = "equal"
    two.circle((0, 0), 1, color="ink", width=0.9)
    long, short = 0.05 * math.sqrt(1 + B), 0.05
    for i in range(-4, 5):
        for j in range(-4, 5):
            x, y = 0.24 * i, 0.24 * j
            r = math.hypot(x, y)
            if 0 < r < 0.88:
                c, s = x / r, y / r
                two.path([(x + long * math.cos(t) * c - short * math.sin(t) * s,
                           y + long * math.cos(t) * s + short * math.sin(t) * c)
                          for t in (math.pi * k / 18 for k in range(36))],
                         color="accent", width=0.7, closed=True, fill=tint("accent", 0.8))
    two.point((0, 0), color="ink", r=1.3)
