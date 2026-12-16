"""C1, Chapter 2, fig:nle-cobweb-orders. Two fixed point iterations for x = cos x, drawn as cobwebs.

Left: g(x) = cos x from x0 = 1, with g'(p) = -sin p = -0.6736, so the errors change sign and shrink by about 0.67.
Right: Newton's map N(x) = x - (x - cos x)/(1 + sin x) from x0 = 0, with N'(p) = 0. The program checks the slopes by
central differences, that the cobweb of g alternates around p = 0.7390851332151607, and that N reaches p to 1e-4
in three steps (x3 - p = 2.8e-5) while g needs more than 15 steps.
"""

import math

from mhb.figlib import FULL, figure, style

P = 0.7390851332151607


def N(x):
    return x - (x - math.cos(x)) / (1 + math.sin(x))


h = 1e-6
assert abs((math.cos(P + h) - math.cos(P - h)) / (2 * h) + 0.6736) < 1e-4
assert abs((N(P + h) - N(P - h)) / (2 * h)) < 1e-6


def orbit(g, x0, n):
    xs = [x0]
    for _ in range(n):
        xs.append(g(xs[-1]))
    return xs


G = orbit(math.cos, 1.0, 8)
assert all((G[k] - P) * (G[k + 1] - P) < 0 for k in range(8))
assert next(k for k, x in enumerate(orbit(math.cos, 1.0, 40)) if abs(x - P) < 1e-4) > 15
NN = orbit(N, 0.0, 3)
assert NN[1] == 1.0 and abs(NN[3] - P) < 1e-4 and round(NN[3] - P, 6) == 2.8e-5

ALT = ("Two square plots over [0, 1.05] with the diagonal y = x. Left: the curve y = cos x and a cobweb from x = 1 "
       "that spirals in to the crossing at 0.739, with the steps changing sides. Right: the curve of Newton's map, "
       "flat where it meets the diagonal at 0.739, and a cobweb from 0 that goes to 1, then 0.750, then onto the "
       "fixed point.")


def panel(c, g, xs, name):
    c.axes(0, 1.05, 0, 1.05, xlabel="x", ylabel="", xticks=[0, 0.5, 1], yticks=[0.5, 1], zero="0", over=0.06)
    c.segment((0, 0), (1.05, 1.05), color="muted", width=style.CONSTR)
    c.function(g, 0, 1.05, color="accent", width=style.CURVE)
    path = [(xs[0], 0)]
    for k in range(len(xs) - 1):
        path += [(xs[k], xs[k + 1]), (xs[k + 1], xs[k + 1])]
    c.polyline(path, color="ink", width=style.VECTOR)
    c.point((P, P), r=1.4)
    c.label((0.55, 0.12), name, pos="right", size="footnotesize")


@figure("c1-nle-cobweb-orders", size=(FULL, 2.5), panels=2, aspect="equal", alt=ALT)
def cobweb(left, right):
    panel(left, math.cos, G, r"g(x) = \cos x")
    panel(right, N, NN, r"N(x)")
