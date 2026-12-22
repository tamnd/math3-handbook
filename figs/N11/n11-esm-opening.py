"""N11, Chapter 2, fig:esm-opening. One bump at three scales, and its norms.

u(x) = (1 - |x|^2)_+^2 in R^3 and u(rx) for r = 1, 2, 4. The program computes the norms by Simpson's rule and checks that
they scale like r^(-3/q) and r^(-1/2), so that only the norm in L^6 falls like the norm of the gradient.
"""

import math

from mhb.figlib import FULL, figure


def u(s):
    return max(1 - s * s, 0.0) ** 2


def du(s):
    return -4 * s * max(1 - s * s, 0.0)


def norm(f, r, q, n=2000):
    """The norm in L^q(R^3) of the radial function s -> f(r s), which is 0 for r s > 1."""
    h = 1 / r / n
    total = sum((4 if i % 2 else 2) * abs(f(r * i * h)) ** q * (i * h) ** 2 for i in range(1, n))
    return (4 * math.pi * h / 3 * total) ** (1 / q)


SCALES = [1, 2, 4]
QS = [4, 6, 10]
BARS = {r: [r * norm(du, r, 2) / norm(du, 1, 2)] + [norm(u, r, q) / norm(u, 1, q) for q in QS] for r in SCALES}
for r in SCALES:
    want = [r ** -0.5] + [r ** (-3 / q) for q in QS]
    assert max(abs(a - b) for a, b in zip(BARS[r], want)) < 1e-9
    assert abs(BARS[r][0] - BARS[r][2]) < 1e-9
assert BARS[4][1] < BARS[4][2] < BARS[4][3]

COLORS = [("ink", "ink!70"), ("muted", "ink!12"), ("accent", "accent!60"), ("muted", "ink!12")]
ALT = ("Two panels. (a) Three bumps of the same height over an axis, one inside the other. Each is half as wide as the one "
       "before. (b) Three groups of four bars for r = 1, 2 and 4. In the first group all bars have the height 1. In each "
       "group the first and the third bar are equal, the second is shorter and the fourth is taller.")


@figure("n11-esm-opening", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.axes(-1.15, 1.15, 0, 1.1, xlabel="x_1", ylabel="", xticks=[-1, 1], yticks=[], over=0.08)
    one.label((0, 1), "1", pos="above right", size="scriptsize", gap=3)
    xs = [-1.1 + i / 200 for i in range(441)]
    for r, col, w in ((4, "accent", 1.0), (2, "accent", 1.0), (1, "ink", 1.4)):
        one.path([(x, u(r * x)) for x in xs], color=col, width=w)
    one.label((0.6, u(0.6)), "u(x)", pos="above right", size="scriptsize", gap=2)
    one.label((-0.62, 0.62), "u(4x)", pos="left", size="scriptsize", color="accent", gap=2)
    one.segment((-0.62, 0.62), (-0.118, 0.62), color="accent", width=0.4)
    two.axes(0, 15.4, 0, 1.1, xlabel="", ylabel="", xticks=[], yticks=[0.5, 1], over=0.08)
    for g, r in enumerate(SCALES):
        x0 = 0.8 + 5 * g
        for i, h in enumerate(BARS[r]):
            edge, fill = COLORS[i]
            two.polygon([(x0 + i, 0), (x0 + i + 0.85, 0), (x0 + i + 0.85, h), (x0 + i, h)], fill=fill, color=edge, width=0.5)
        two.label((x0 + 1.95, 0), f"r = {r}", pos="below", size="scriptsize", gap=3)
    for i, name in enumerate((r"\nabla u", "L^4", "L^6", "L^{10}")):
        two.label((0.8 + 5 + i + 0.42, BARS[2][i]), name, pos="above", size="scriptsize", gap=2)
