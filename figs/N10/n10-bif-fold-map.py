"""N10, Chapter 5, fig:bif-fold-map. The fold of x -> mu e^x at mu = 1/e (ex:bif-exp-fold).

The fixed points satisfy mu = x e^{-x}, and their multiplier is mu e^x = x. For mu = 0.3 the program finds the two
fixed points by bisection (0.4894 attracts, 1.7813 repels), checks that at mu = 1/e the graph touches the diagonal at
x = 1 with slope 1, and that for mu = 0.39 > 1/e there is no fixed point. It draws the cobweb of the orbit of 0 for
mu = 0.39 and checks that 11 of its points lie in [0.5, 1.5], the slow passage through the gap near x = 1.
"""

import math

from mhb.figlib import figure, style

from n10kit import cobweb_points, draw_graph, orbit

A, B = 0.0, 2.2
MUS = (0.3, 1 / math.e, 0.39)


def bisect(g, a, b):
    for _ in range(80):
        m = (a + b) / 2
        if (g(a) > 0) == (g(m) > 0):
            a = m
        else:
            b = m
    return (a + b) / 2


g = lambda x: x * math.exp(-x) - 0.3
P1, P2 = bisect(g, 0, 1), bisect(g, 1, 3)
assert abs(P1 - 0.4894) < 5e-5 and abs(P2 - 1.7813) < 5e-5
assert P1 < 1 < P2                                   # multipliers x: the first attracts, the second repels
assert abs(math.exp(1) / math.e - 1) < 1e-15        # at mu = 1/e, f(1) = 1 and f'(1) = 1
assert min(0.39 * math.exp(x / 1000) - x / 1000 for x in range(0, 4000)) > 0
ORB = orbit(lambda x: 0.39 * math.exp(x), 0.0, 16)
assert sum(1 for x in ORB if 0.5 <= x <= 1.5) == 11
N = max(k for k, x in enumerate(ORB) if x <= B)      # the cobweb steps that stay in the window

ALT = ("The diagonal and three increasing exponential curves on the square from 0 to 2.2. The lowest curve crosses "
       "the diagonal twice, at a solid dot near 0.49 and a hollow dot near 1.78. The middle curve touches the "
       "diagonal at x = 1. The highest curve lies above the diagonal, and a staircase from 0 climbs between it and "
       "the diagonal, with small steps near x = 1 and large ones after.")


@figure("n10-bif-fold-map", size=(3.3, 3.0), alt=ALT)
def fold_map(c):
    c.view(A - 0.12, B + 0.25, A - 0.12, B + 0.25)
    c.axes(A, B, A, B, xlabel="x", ylabel="", xticks=(1, 2), yticks=(1, 2), over=0.1)
    c.path([(A, A), (B, B)], color="muted", width=style.CTRL, dash="dashed")
    pts = cobweb_points(lambda x: 0.39 * math.exp(x), 0.0, N)
    c.path(pts, color="ink", width=style.CONSTR)
    for mu, col in zip(MUS, ("muted", "ink", "accent")):
        draw_graph(c, lambda x, m=mu: m * math.exp(x), A, B, color=col, width=style.CURVE)
    c.point((P1, P1), r=1.7)
    c.point((P2, P2), r=1.7, hollow=True)
    c.point((1, 1), r=1.7, hollow=True)
    c.label((1.98, 0.3 * math.exp(1.98)), r"\mu = 0.3", pos="right", size="footnotesize")
    c.label((1.42, 0.39 * math.exp(1.42)), r"\mu = 0.39", pos="left", size="footnotesize")
