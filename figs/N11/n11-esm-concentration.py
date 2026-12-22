"""N11, Chapter 2, fig:esm-concentration. Bubbles that concentrate at 0.

u_k(x) = k^(1/2) phi(kx) in R^3 with phi(x) = (1 - |x|^2)_+^2, k = 1, 2, 4. The program checks that the integral of u_k^6
does not depend on k and that the integral of u_k^2 is k^(-2) times the integral for k = 1.
"""

import math

from mhb.figlib import FULL, figure


def u(k, r):
    return math.sqrt(k) * max(1 - (k * r) ** 2, 0.0) ** 2


def density(k, r, q):
    return 4 * math.pi * r * r * u(k, r) ** q


def area(k, q, n=2000):
    h = 1 / k / n
    return h / 3 * sum((4 if i % 2 else 2) * density(k, i * h, q) for i in range(1, n))


KS = [1, 2, 4]
for k in KS:
    assert abs(area(k, 6) / area(1, 6) - 1) < 1e-9
    assert abs(area(k, 2) / area(1, 2) - k ** -2) < 1e-9

COLOR = {1: "ink", 2: "muted", 4: "accent"}
XS = [i / 400 for i in range(421)]
ALT = ("Three panels over the axis r, each with three curves for k = 1, 2 and 4. (a) Bumps that start at the heights 1, 1.41 "
       "and 2 and are narrower for larger k. (b) Hills of the same area that are higher, narrower and nearer to 0 for larger k. "
       "(c) Hills that are lower and narrower for larger k, so that the area shrinks quickly.")


@figure("n11-esm-concentration", size=(FULL * 0.95, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def draw(one, two, three):
    one.axes(0, 1.08, 0, 2.1, xlabel="r", ylabel="u_k", xticks=[1], yticks=[1, 2], over=0.06)
    two.axes(0, 1.08, 0, 1.6, xlabel="r", ylabel="", xticks=[1], yticks=[1], over=0.06)
    three.axes(0, 1.08, 0, 1.15, xlabel="r", ylabel="", xticks=[1], yticks=[1], over=0.06)
    for k in KS:
        w = 1.0 if k == 2 else 1.3
        two.polygon([(x, density(k, x, 6)) for x in XS if x <= 1 / k], fill=None, color=COLOR[k], width=w)
        one.path([(x, u(k, x)) for x in XS], color=COLOR[k], width=w)
        three.path([(x, density(k, x, 2)) for x in XS], color=COLOR[k], width=w)
    one.label((0.1, u(4, 0.1)), "k = 4", pos="right", size="scriptsize", color="accent", gap=3)
    one.label((0.55, u(1, 0.55)), "k = 1", pos="above right", size="scriptsize", gap=2)
    two.label((0.12, 1.3), "k = 4", pos="right", size="scriptsize", color="accent", gap=2)
    two.label((0.42, density(1, 0.42, 6)), "k = 1", pos="above right", size="scriptsize", gap=2)
    three.label((0.6, density(1, 0.6, 2)), "k = 1", pos="above right", size="scriptsize", gap=2)
    three.label((0.01, 0.84), "k = 4", pos="above right", size="scriptsize", color="accent", gap=2)
    three.segment((0.11, 0.84), (0.112, 0.28), color="accent", width=0.4)
