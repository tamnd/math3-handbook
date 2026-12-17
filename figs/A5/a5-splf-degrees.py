"""A5, Chapter 2, fig:splf-degrees. Degrees of six splitting fields over Q against the bound n!.

The bars are on a log scale, since n! runs from 2 to 120. The degrees are the ones the chapter finds: 2 for x^2 - 2,
6 for x^3 - 2, 8 for x^4 - 2, 4 for x^5 - 1 (the field Q(zeta_5)), 4 for x^4 + 1 (the field Q(zeta_8)) and 3 for
x^3 - 3x + 1 (cyclic cubic, discriminant 81). The program checks the bounds, the divisibility of n! by each degree,
and the discriminant.
"""

import math

from mhb.figlib import figure, tint

DATA = [("x^2 - 2", 2, 2), ("x^3 - 2", 3, 6), ("x^4 - 2", 4, 8), ("x^5 - 1", 5, 4), ("x^4 + 1", 4, 4),
        ("x^3 - 3x + 1", 3, 3)]
for _, n, d in DATA:
    assert math.factorial(n) % d == 0 and d <= math.factorial(n)
# discriminant of x^3 + p x + q is -4p^3 - 27q^2
assert -4 * (-3) ** 3 - 27 * 1 ** 2 == 81 == 9 ** 2
assert [d == math.factorial(n) for _, n, d in DATA] == [True, True, False, False, False, False]

ALT = ("Six bars on a logarithmic scale, one per polynomial. x squared minus 2: degree 2, bound 2. x cubed minus 2: "
       "degree 6, bound 6. x to the 4 minus 2: degree 8, bound 24. x to the 5 minus 1: degree 4, bound 120. x to the "
       "4 plus 1: degree 4, bound 24. x cubed minus 3x plus 1: degree 3, bound 6. A short dashed mark shows the bound "
       "on each bar; only the first two bars reach it.")

S = 0.55  # height per factor 2


def h(v):
    return S * math.log2(v)


@figure("a5-splf-degrees", size=(5.3, 2.5), alt=ALT)
def bars(c):
    top = h(120) + 0.3
    c.path([(-0.6, 0), (5 * 1.3 + 0.6, 0)], color="ink", width=0.5)
    c.path([(-0.6, 0), (-0.6, top)], color="ink", width=0.5, arrow="->")
    c.label((-0.6, top), r"[L : \mathbb{Q}]", pos="right", size="footnotesize", gap=3)
    for v in (1, 2, 4, 8, 24, 120):
        c.tick((-0.6, h(v)), (1, 0))
        c.label((-0.6, h(v)), str(v), pos="left", size="footnotesize", gap=2.6)
    for i, (name, n, d) in enumerate(DATA):
        x = 1.3 * i
        c.polygon([(x - 0.3, 0), (x + 0.3, 0), (x + 0.3, h(d)), (x - 0.3, h(d))], fill=tint("accent", 0.85),
                  color="accent", width=0.6)
        c.label((x, h(d) / 2), str(d), pos="center", size="footnotesize")
        b = math.factorial(n)
        c.segment((x - 0.42, h(b)), (x + 0.42, h(b)), color="ink", width=0.9, dash="dashed")
        c.label((x + 0.42, h(b)), f"{n}! = {b}" if b != d else f"{n}!", pos="right", size="scriptsize", gap=1.5)
        c.label((x, 0), name, pos="below", size="footnotesize", gap=3)
