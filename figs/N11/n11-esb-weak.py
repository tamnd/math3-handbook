"""N11, Chapter 1, fig:esb-weak. Both sides of the definition of the weak derivative as areas.

u = max(1 - |x|, 0), and phi is the bump exp(1 - 1/(1 - s^2)) with s = (x - 0.45)/1.2. The program checks that the
integrals of u phi' and of u' phi add up to 0, and that neither is 0.
"""

import math

from mhb.figlib import FULL, figure

C, R = 0.45, 1.2


def u(x):
    return max(1 - abs(x), 0.0)


def du(x):
    return 0.0 if abs(x) >= 1 else (-1.0 if x > 0 else 1.0)


def phi(x):
    s = (x - C) / R
    return math.exp(1 - 1 / (1 - s * s)) if abs(s) < 1 else 0.0


def dphi(x):
    s = (x - C) / R
    return phi(x) * (-2 * s / (1 - s * s) ** 2) / R if abs(s) < 1 else 0.0


def integral(f, cuts):
    total = 0.0
    for a, b in zip(cuts, cuts[1:]):
        n = 4000
        h = (b - a) / n
        total += h * sum(f(a + (i + 0.5) * h) for i in range(n))
    return total


CUTS = [-1, 0, 1]
A = integral(lambda x: u(x) * dphi(x), CUTS)
B = integral(lambda x: du(x) * phi(x), CUTS)
assert abs(A + B) < 1e-6 and A > 0.2

ALT = ("Three panels. (a) A hat with the top at height 1 over 0, and a smooth bump whose top is right of 0. (b) The "
       "product of the hat and the slope of the bump: a large shaded area above the axis on the left and a smaller one "
       "below the axis on the right. (c) The product of the slope of the hat and the bump: a small shaded area above the "
       "axis left of 0 and, after a jump, a large one below the axis right of 0.")


def grid(a, b, n=120):
    return [a + (b - a) * i / n for i in range(n + 1)]


@figure("n11-esb-weak", size=(FULL * 0.95, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def draw(one, two, three):
    one.axes(-1.4, 1.9, 0, 1.25, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[1], over=0.1)
    one.path([(-1.3, 0), (-1, 0), (0, 1), (1, 0), (1.8, 0)], color="ink", width=1.4)
    one.path([(x, phi(x)) for x in grid(-1.3, 1.8, 240)], color="accent", width=1.2)
    one.label((-0.5, 0.5), "u", pos="above left", gap=2)
    one.label((1.0, phi(1.0)), r"\varphi", pos="above right", color="accent", gap=2)
    left = [(x, u(x) * dphi(x)) for x in grid(-1, C)]
    right = [(x, u(x) * dphi(x)) for x in grid(C, 1)]
    for c in (two, three):
        c.axes(-1.4, 1.9, -1.15, 1.15, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[], over=0.1, bare=("x1",))
        c.label((1, 0), "1", pos="above", size="footnotesize", gap=4)
    two.polygon(left + [(C, 0), (-1, 0)], fill="accent!20", color="accent!20", width=0.2)
    two.polygon(right + [(1, 0), (C, 0)], fill="ink!15", color="ink!15", width=0.2)
    two.path(left + right[1:], color="ink", width=1.1)
    two.label((0.35, 0.8), r"u \varphi'", pos="above right", gap=2)
    left = [(x, phi(x)) for x in grid(-1, 0)]
    right = [(x, -phi(x)) for x in grid(0, 1)]
    three.polygon(left + [(0, 0), (-1, 0)], fill="accent!20", color="accent!20", width=0.2)
    three.polygon(right + [(1, 0), (0, 0)], fill="ink!15", color="ink!15", width=0.2)
    three.path(left, color="ink", width=1.1)
    three.path([(0, -phi(0))] + right[1:] + [(1, 0)], color="ink", width=1.1)
    three.label((0.35, 0.8), r"u' \varphi", pos="above right", gap=2)
