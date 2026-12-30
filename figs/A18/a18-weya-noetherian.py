"""A18, Chapter 1, fig:weya-noetherian. The grid of monomials x^a xi^b of k[x, xi], the graded ring of A_1(k) for the
order filtration, with the regions a >= 1, a >= 2, a >= 3: the graded ideals gr(A_1 x^m) for m = 1, 2, 3, shaded
darker as m grows. Bars under the grid mark the three regions, which run off to the right. Checked with exact products
of normal forms: for 300 random P in A_1 with exponents up to 4 and m = 1, 2, 3, the symbol of P x^m for the order
filtration is sigma(P) x^m, so every term of it has a >= m; every monomial x^a xi^b with a >= m (a, b <= 6) is the
symbol of x^(a-m) d^b x^m; and x^m, whose symbol has a = m, is not in A_1 x^(m+1), so the chain is strict."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style, tint  # noqa: E402

import random  # noqa: E402
from math import comb, factorial  # noqa: E402


def mul(P, Q):
    """The product in A_1 of normal forms {(a, b): coefficient} for x^a d^b."""
    out = {}
    for (a, b), u in P.items():
        for (c, e), v in Q.items():
            for j in range(min(b, c) + 1):
                key = (a + c - j, b + e - j)
                out[key] = out.get(key, 0) + u * v * factorial(j) * comb(b, j) * comb(c, j)
    return {k: v for k, v in out.items() if v}


def symbol(P):
    """The symbol for the order filtration: the terms of largest b, as {(a, b): coefficient} for x^a xi^b."""
    m = max(b for a, b in P)
    return {k: v for k, v in P.items() if k[1] == m}


rng = random.Random(18)
for m in (1, 2, 3):
    xm = {(m, 0): 1}
    for _ in range(300):
        P = {}
        while not P:
            P = {(rng.randrange(5), rng.randrange(5)): rng.randrange(-5, 6) for _ in range(rng.randrange(1, 6))}
            P = {k: v for k, v in P.items() if v}
        S = symbol(mul(P, xm))
        assert S == {(a + m, b): v for (a, b), v in symbol(P).items()}
        assert all(a >= m for a, b in S)
    for a in range(m, 7):
        for b in range(7):
            assert symbol(mul({(a - m, b): 1}, xm)) == {(a, b): 1}
    # x^m has symbol x^m, with a = m < m + 1, so it is not in A_1 x^(m+1)
    assert symbol(xm) == {(m, 0): 1} and m < m + 1

NA, NB = 6, 3
KS = {1: 0.88, 2: 0.74, 3: 0.58}       # the share of white in the tint of the region a >= m, beyond a = m + 1

ALT = ("A grid of dots with an a axis to the right and a b axis upward; the dot at (a, b) stands for x to the a xi to "
       "the b. Three nested regions are shaded: everything right of a = 1, darker right of a = 2, darker still right "
       "of a = 3. They run off to the right. Under the grid three bars start at a = 1, 2 and 3 and run to the right, "
       "labelled gr of A 1 x, gr of A 1 x squared and gr of A 1 x cubed.")


@figure("a18-weya-noetherian", size=(3.7, 2.6), aspect="equal", alt=ALT)
def draw(c):
    E = 0.42
    x1, y0, y1 = NA + E, -E, NB + E
    for m in (1, 2, 3):
        right = m + 0.5 if m < 3 else x1
        c.path([(m - 0.5, y0), (right, y0), (right, y1), (m - 0.5, y1)], color=None, closed=True,
               fill=tint("accent", KS[m]), layer=1)
        c.segment((m - 0.5, y0), (m - 0.5, y1), color="accent", width=style.VECTOR)
    c.label((x1, NB / 2), r"\cdots", pos="right", gap=3)
    ya = -0.75
    c.path([(-0.3, ya), (NA + 0.6, ya)], color="ink", width=style.AXIS, arrow="->")
    c.path([(-0.75, -0.3), (-0.75, NB + 0.6)], color="ink", width=style.AXIS, arrow="->")
    c.label((NA + 0.6, ya), "a", pos="right", gap=2)
    c.label((-0.75, NB + 0.6), "b", pos="above", gap=2)
    for x in range(NA + 1):
        c.tick((x, ya), (0, 1))
        c.label((x, ya), str(x), pos="below", size="footnotesize", gap=2.6)
    for y in range(NB + 1):
        c.tick((-0.75, y), (1, 0))
        c.label((-0.75, y), str(y), pos="left", size="footnotesize", gap=2.6)
    for a in range(NA + 1):
        for b in range(NB + 1):
            c.point((a, b), r=1.6 if a >= 1 else 1.2, color="ink" if a >= 1 else "muted")
    names = {1: "x", 2: "x^2", 3: "x^3"}
    for m in (1, 2, 3):
        y = ya - 0.55 - 0.5 * m
        c.path([(m - 0.5, y), (x1 + 0.3, y)], color="accent", width=style.VECTOR, arrow="->")
        c.tick((m - 0.5, y), (0, 1), length=4.0, color="accent", width=style.VECTOR)
        c.label((m - 0.5, y), rf"\operatorname{{gr}}(A_1 {names[m]})", pos="left", gap=3, size="footnotesize")
