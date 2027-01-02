"""D6, Chapter 2, fig:symf-plethysm. The ten monomials of h_2 in four variables, and the three ways to get x1 x2 x3 x4.

The program lists the monomials x_i x_j with i <= j <= 4, and all unordered pairs of them (with repetition). It checks
that there are 10 monomials and 55 pairs, and that exactly three pairs have the product x1 x2 x3 x4. It also checks
the coefficients 1, 1, 2, 2, 3 of m_4, m_31, m_22, m_211, m_1111 in h_2[h_2].
"""

from collections import Counter
from itertools import combinations_with_replacement

from mhb.figlib import FULL, figure, style, tint

MONO = [(i, j) for i in range(1, 5) for j in range(i, 5)]
assert len(MONO) == 10
PAIRS = list(combinations_with_replacement(MONO, 2))
assert len(PAIRS) == 55


def product(pair):
    e = [0] * 5
    for i, j in pair:
        e[i] += 1
        e[j] += 1
    return tuple(e[1:])


COUNT = Counter(product(p) for p in PAIRS)
assert [COUNT[e] for e in [(4, 0, 0, 0), (3, 1, 0, 0), (2, 2, 0, 0), (2, 1, 1, 0), (1, 1, 1, 1)]] == [1, 1, 2, 2, 3]
FOUR = [p for p in PAIRS if product(p) == (1, 1, 1, 1)]
assert sorted(FOUR) == [((1, 2), (3, 4)), ((1, 3), (2, 4)), ((1, 4), (2, 3))]


def name(m):
    i, j = m
    return f"x_{i}^2" if i == j else f"x_{i} x_{j}"


ALT = ("Ten small boxes with monomials. Top row: x1 squared, x2 squared, x3 squared, x4 squared. Middle row: x1 x2, "
       "x1 x3, x1 x4. Bottom row: x3 x4, x2 x4, x2 x3. Vertical lines join x1 x2 with x3 x4, x1 x3 with x2 x4, and "
       "x1 x4 with x2 x3. These are the three pairs whose product is x1 x2 x3 x4.")


def box(c, at, text, on):
    x, y = at
    c.rounded_rect(x - 0.32, y - 0.15, x + 0.32, y + 0.15, 0.06, fill=tint("accent", 0.35) if on else "white",
                   color="ink", width=style.CTRL)
    c.label(at, text, pos="center", size="small")


@figure("d6-symf-plethysm", size=(FULL * 0.7, 1.9), alt=ALT)
def plethysm(c):
    for k in range(4):
        box(c, (k * 0.9, 0.0), name((k + 1, k + 1)), False)
    for k, (a, b) in enumerate(FOUR):
        x = 0.45 + k * 0.9
        c.segment((x, -0.65), (x, -1.15), color="accent", width=style.VECTOR)
        box(c, (x, -0.5), name(a), True)
        box(c, (x, -1.3), name(b), True)
