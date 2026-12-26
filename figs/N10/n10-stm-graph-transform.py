"""N10, Chapter 3, fig:stm-graph-transform. The graph transform of g(x, y) = (2x, y/2 + (7/2) x^2).

g is the inverse of the map of prop:stm-parabola, so its unstable manifold at 0 is the parabola y = x^2. The image
under g of the graph of sigma is the graph of (Gamma sigma)(x) = sigma(x/2)/2 + (7/8) x^2. The program applies Gamma
four times to sigma_0(x) = -x/2 on a grid, checks the closed form sigma_k(x) = -x/(2 4^k) + (1 - 8^-k) x^2, checks
that g maps sample points of each graph onto the next graph, and checks that the distance to the parabola on
[-2, 2] is 4^-k + 4 8^-k (5, 0.75, 0.125, 0.0234, 0.0049), so it shrinks by a factor that tends to 1/4.
"""

from mhb.figlib import figure, style
from mhb.figlib.tikz import tint


def g(p):
    return (2 * p[0], p[1] / 2 + 3.5 * p[0] ** 2)


def gamma(s):
    return lambda x: s(x / 2) / 2 + 0.875 * x * x


def closed(k):
    return lambda x: -x / (2 * 4 ** k) + (1 - 8.0 ** -k) * x * x


SIG = [lambda x: -x / 2]
for _ in range(4):
    SIG.append(gamma(SIG[-1]))
GRID = [i / 50 for i in range(-110, 111)]
for k, s in enumerate(SIG):
    assert max(abs(s(x) - closed(k)(x)) for x in GRID) < 1e-12
    if k < 4:
        for x in GRID:
            q = g((x, s(x)))
            assert abs(q[1] - SIG[k + 1](q[0])) < 1e-12
D = [max(abs(s(x) - x * x) for x in GRID if abs(x) <= 2) for s in SIG]
for k in range(5):
    assert abs(D[k] - (4.0 ** -k + 4 * 8.0 ** -k)) < 1e-12

STARTS = [0.25, -0.4]
ORBS = []
for a in STARTS:
    o = [(a, SIG[0](a))]
    while abs(2 * o[-1][0]) <= 2.05:
        o.append(g(o[-1]))
    ORBS.append(o)
assert [len(o) for o in ORBS] == [4, 3]

ALT = ("A parabola through the origin in the accent colour. A straight line of negative slope through the origin, "
       "drawn light, and four curves drawn darker and darker, each closer to the parabola; the third and the fourth "
       "lie so close that the parabola hides them. Arrows lead from two points of the straight line to their images "
       "on the later curves.")


@figure("n10-stm-graph-transform", size=(3.3, 2.5), aspect="auto", alt=ALT)
def graph_transform(c):
    c.view(-2.2, 2.35, -1.2, 4.95)
    c.axes(-2.2, 2.2, -1.2, 4.6, xticks=[-2, -1, 1, 2], yticks=[1, 2, 3, 4], over=0.1)
    for k, s in enumerate(SIG):
        c.function(s, -2.2, 2.2, n=441, ymax=4.45, color=tint("ink", 0.8 - 0.17 * k), width=style.VECTOR)
    c.function(lambda x: x * x, -2.1, 2.1, color="accent", width=style.CURVE)
    for o in ORBS:
        for p, q in zip(o, o[1:]):
            c.arrow(p, q, color="ink", width=style.CONSTR)
        for p in o:
            c.point(p, r=1.2)
