"""N11, Chapter 1, fig:esb-reflection. The reflection in a graph, and the values along one vertical line.

psi(x) = 0.35 |x - 0.3| - 0.1 + 0.15 sin 3x, sigma(x, y) = (x, 2 psi(x) - y). The program checks that sigma is its own
inverse and that the extended function is continuous with a corner.
"""

import math

from mhb.figlib import FULL, figure


def psi(x):
    return 0.5 * abs(x - 0.2) - 0.1 + 0.12 * math.sin(3 * x)


def sigma(x, y):
    return (x, 2 * psi(x) - y)


for p in ((-0.8, -0.9), (0.4, -0.5), (0.9, 0.7)):
    assert math.dist(sigma(*sigma(*p)), p) < 1e-12
X0 = -0.7
P0 = psi(X0)


def w(y):
    return 0.35 + 0.9 * y - 0.28 * y * y


def ext(y):
    return w(y) if y >= P0 else w(2 * P0 - y)


assert abs(ext(P0 - 1e-9) - ext(P0 + 1e-9)) < 1e-8
assert (ext(P0 + 1e-4) - ext(P0)) > 0 and (ext(P0 - 1e-4) - ext(P0)) > 0

ALT = ("Two panels. (a) A shaded region above a graph with one corner. On three vertical dashed lines a hollow point below "
       "the graph is joined by an arrow to a filled point above it, as far from the graph. (b) A curve over a horizontal "
       "axis for the height. It rises to the right of the mark psi, and to the left it is the mirror image, so that it has a "
       "sharp lowest point at psi.")


@figure("n11-esb-reflection", size=(FULL * 0.9, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.view(-1.35, 1.45, -1.15, 1.45)
    xs = [-1.25 + 2.5 * i / 250 for i in range(251)]
    g = [(x, psi(x)) for x in xs]
    one.polygon(g + [(1.25, 1.35), (-1.25, 1.35)], fill="accent!15", color="accent!15", width=0.2)
    one.path(g, color="ink", width=1.4)
    for x, t in ((X0, 0.65), (0.2, 0.55), (0.85, 0.75)):
        q = (x, psi(x) - t)
        r = sigma(*q)
        one.arrow(q, (r[0], r[1] - 0.05), color="muted", width=0.6, dash="dashed")
        one.point(q, color="ink", hollow=True, r=1.8)
        one.point(r, color="accent", r=1.8)
    one.label((X0, P0 - 0.65), "y", pos="below", size="footnotesize", gap=3)
    one.label((X0, P0 + 0.65), r"\sigma(y)", pos="right", size="footnotesize", color="accent", gap=3)
    one.label((1.25, psi(1.25)), r"\psi", pos="below right", size="footnotesize", gap=2)
    one.label((0.15, 1.15), r"\Omega", pos="center")
    two.axes(P0 - 1.05, P0 + 1.05, 0, 1.35, xlabel="y_n", ylabel="", xticks=[], yticks=[], over=0.08, origin=(P0 - 1.05, 0))
    ys = [P0 - 1 + i / 100 for i in range(201)]
    two.path([(y, ext(y)) for y in ys if y <= P0 + 1e-9], color="accent", width=1.4, dash="dashed")
    two.path([(y, ext(y)) for y in ys if y >= P0 - 1e-9], color="ink", width=1.4)
    two.segment((P0, 0), (P0, ext(P0)), color="muted", width=0.5, dash="dotted")
    two.label((P0, 0), r"\psi(y')", pos="below", size="footnotesize", gap=3)
    two.label((P0 + 0.55, ext(P0 + 0.55)), "w", pos="above left", gap=2)
    two.label((P0 - 0.55, ext(P0 - 0.55)), r"w \circ \sigma", pos="above right", color="accent", size="footnotesize", gap=2)
