"""T5, Chapter 8, fig:ldif-upper. The step function 1 - 1/|G^v| for two cyclotomic fields.

The upper breaks of Q_p(zeta_{p^n}) are 0 (for p > 2) and 1, ..., n - 1; the steps are computed from the group orders.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

FIELDS = [(r"\mathbb{Q}_3(\zeta_9)", 3, 2, [(-1, 0, 6), (0, 1, 3)]),
          (r"\mathbb{Q}_2(\zeta_8)", 2, 3, [(-1, 1, 4), (1, 2, 2)])]
for _, p, n, steps in FIELDS:
    degree = p ** (n - 1) * (p - 1)
    d = degree * sum((b - a) * (1 - Fraction(1, g)) for a, b, g in steps)
    assert d == p ** (n - 1) * (n * p - n - 1)

ALT = ("Two step functions of v from -1. The left one has the height 5/6 up to 0 and 2/3 up to 1. The right one has "
       "the height 3/4 up to 1 and 1/2 up to 2. After that both are 0. A dashed line marks the height 1.")


@figure("t5-ldif-upper", size=(FULL, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.75, 7.35, -0.24, 1.4)
    for k, (name, _, _, steps) in enumerate(FIELDS):
        x0 = 4.7 * k
        for a, b, g in steps:
            h = 1 - 1 / g
            c.region([(x0 + a, 0), (x0 + b, 0), (x0 + b, h), (x0 + a, h)], color="accent", edge="accent", width=0.9)
            c.label((x0 + (a + b) / 2, h / 2), rf"\tfrac{{{g - 1}}}{{{g}}}", pos="center", size="small", gap=0)
        c.arrow((x0 - 1, 0), (x0 + 2.5, 0), color="ink", width=0.7)
        c.arrow((x0 - 1, 0), (x0 - 1, 1.25), color="ink", width=0.7)
        c.segment((x0 - 1, 1), (x0 + 2.4, 1), color="muted", width=0.7, dash="dashed")
        for v in range(-1, 3):
            c.tick((x0 + v, 0))
            c.label((x0 + v, -0.13), str(v), pos="center", size="scriptsize", color="muted", gap=0)
        c.label((x0 + 2.55, -0.13), "v", pos="center", size="footnotesize", gap=0)
        for y in (0, 1):
            c.label((x0 - 1.1, y), str(y), pos="left", size="scriptsize", color="muted", gap=0)
        c.label((x0 + 0.9, 1.2), name, pos="center", size="footnotesize", gap=0)
