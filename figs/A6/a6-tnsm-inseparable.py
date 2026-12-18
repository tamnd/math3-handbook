"""A6, Chapter 5, fig:tnsm-inseparable. The nilpotent ε = u ⊗ 1 - 1 ⊗ u of K ⊗_k K for k = F_p(t), K = k(u), u^p = t.

K ⊗_k K is K[x]/((x - u)^p), and ε is the class of x - u. The program checks, for p = 2, 3, 5, 7, that the binomial
coefficients C(p, j) with 0 < j < p are divisible by p, so (x - u)^p = x^p - u^p over F_p; it expands (x - u)^p as a
polynomial in x and u with coefficients mod p to confirm this; and it checks that in K[x]/((x - u)^p), written in the
basis 1, ε, ..., ε^(p - 1), multiplication by ε moves each basis vector one step and sends ε^(p - 1) to 0.
"""

from math import comb

from mhb.figlib import FULL, figure

PS = (2, 3, 5)
for p in (2, 3, 5, 7):
    assert all(comb(p, j) % p == 0 for j in range(1, p))
    poly = {}  # (x - u)^p as {(i, j): coefficient} for x^i u^j, mod p
    for j in range(p + 1):
        c = comb(p, j) * (-1) ** j % p
        if c:
            poly[(p - j, j)] = c
    assert poly == {(p, 0): 1, (0, p): (-1) % p}


def times_eps(v, p):
    """Multiply by ε in the basis 1, ε, ..., ε^(p - 1): the coordinates move one place, the last falls off."""
    return [0] + v[:-1]


for p in PS:
    v = [1] + [0] * (p - 1)
    for k in range(1, p):
        v = times_eps(v, p)
        assert v == [1 if i == k else 0 for i in range(p)]
    assert times_eps(v, p) == [0] * p

ALT = ("Three rows of dots joined by arrows, for p = 2, 3 and 5. Each row starts at 1 and runs through the powers of "
       "ε up to ε^(p - 1), and the last arrow ends at a hollow dot 0. Every arrow is multiplication by ε, so ε^p = 0 "
       "while the powers before it are not 0.")


@figure("a6-tnsm-inseparable", size=(FULL, 1.9), alt=ALT)
def inseparable(c):
    dx = 1.3
    for row, p in enumerate(PS):
        y = -0.8 * row
        c.label((-0.9, y), f"p = {p}", pos="center", size="scriptsize", gap=0)
        for k in range(p + 1):
            q = (k * dx, y)
            if k < p:
                c.point(q, r=2.0, color="series1" if k else "ink")
                c.label(q, "1" if k == 0 else ("\\varepsilon" if k == 1 else f"\\varepsilon^{k}"), pos="above",
                        size="scriptsize")
            else:
                c.point(q, r=2.0, hollow=True)
                c.label(q, "0", pos="above", size="scriptsize")
            if k:
                c.arrow(((k - 1) * dx + 0.15, y), (k * dx - 0.15, y), color="muted", width=0.6)
