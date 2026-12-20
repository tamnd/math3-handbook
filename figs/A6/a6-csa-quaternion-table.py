"""A6, Chapter 13, fig:csa-quaternion-table. The multiplication table of (a, b)_k in the basis 1, i, j, ij.

The program writes each basis vector as i^e j^f with e, f in {0, 1}, multiplies by i^e j^f i^g j^h =
(-1)^(f g) i^(e + g) j^(f + h), and reduces with i^2 = a and j^2 = b. It checks the result against the 4 by 4
matrices of left multiplication for random a, b, and against the table printed in the figure: the diagonal holds the
squares 1, a, b, -ab, with a, b, -ab shaded, and off the diagonal the products of two of i, j, ij anticommute.
"""

import random
from itertools import product

from mhb.figlib import FULL, figure

BASIS = [(0, 0), (1, 0), (0, 1), (1, 1)]
NAMES = ["1", "i", "j", "ij"]


def mul_basis(x, y):
    """The product of two basis vectors: (sign, power of a, power of b, basis vector)."""
    (e, f), (g, h) = x, y
    sign = -1 if f * g else 1
    ei, fj = e + g, f + h
    return sign, ei // 2, fj // 2, (ei % 2, fj % 2)


def tex(entry):
    sign, pa, pb, v = entry
    coef = ("a" if pa else "") + ("b" if pb else "")
    name = NAMES[BASIS.index(v)]
    if coef and name == "1":
        body = coef
    elif coef:
        body = coef + name
    else:
        body = name
    return ("-" if sign < 0 else "") + body


TABLE = [[tex(mul_basis(x, y)) for y in BASIS] for x in BASIS]
assert TABLE == [["1", "i", "j", "ij"],
                 ["i", "a", "ij", "aj"],
                 ["j", "-ij", "b", "-bi"],
                 ["ij", "-aj", "bi", "-ab"]]


def qmul(x, y, a, b):
    return (x[0] * y[0] + a * x[1] * y[1] + b * x[2] * y[2] - a * b * x[3] * y[3],
            x[0] * y[1] + x[1] * y[0] + b * (x[3] * y[2] - x[2] * y[3]),
            x[0] * y[2] + x[2] * y[0] + a * (x[1] * y[3] - x[3] * y[1]),
            x[0] * y[3] + x[3] * y[0] + x[1] * y[2] - x[2] * y[1])


rng = random.Random(13)
for _ in range(20):
    a, b = rng.choice([-3, -2, -1, 1, 2, 5]), rng.choice([-7, -1, 2, 3])
    for (r, x), (s, y) in product(enumerate(BASIS), repeat=2):
        sign, pa, pb, v = mul_basis(x, y)
        want = [0, 0, 0, 0]
        want[BASIS.index(v)] = sign * a ** pa * b ** pb
        ex, ey = [0] * 4, [0] * 4
        ex[r], ey[s] = 1, 1
        assert list(qmul(ex, ey, a, b)) == want
    for x, y, z in product(range(4), repeat=3):          # associativity on the basis
        e = [[1 if t == u else 0 for t in range(4)] for u in range(4)]
        assert qmul(qmul(e[x], e[y], a, b), e[z], a, b) == qmul(e[x], qmul(e[y], e[z], a, b), a, b)
for r, s in product(range(1, 4), repeat=2):
    if r != s:
        assert TABLE[r][s].lstrip("-") == TABLE[s][r].lstrip("-") and TABLE[r][s] != TABLE[s][r]

ALT = ("A 4 by 4 table with rows and columns 1, i, j, ij. Row 1: 1, i, j, ij. Row i: i, a, ij, aj. Row j: j, minus "
       "ij, b, minus b i. Row ij: ij, minus a j, b i, minus a b. The diagonal cells a, b and minus a b are shaded "
       "in the accent colour.")

W, H = 0.85, 0.42


@figure("a6-csa-quaternion-table", size=(FULL, 2.1), alt=ALT)
def quaternion_table(c):
    for j, name in enumerate(NAMES):
        c.label(((j + 0.5) * W, 0.25), name, pos="center", size="footnotesize")
        c.label((-0.3, -(j + 0.5) * H), name, pos="center", size="footnotesize")
    c.path([(0, 0), (4 * W, 0)], color="ink", width=0.6)
    c.path([(0, 0), (0, -4 * H)], color="ink", width=0.6)
    for i, j in product(range(4), repeat=2):
        x0, y0 = j * W, -(i + 1) * H
        box = [(x0, y0), (x0 + W, y0), (x0 + W, y0 + H), (x0, y0 + H)]
        if i == j and i > 0:
            c.region(box, color="accent")
        c.path(box, closed=True, color="light", width=0.4)
        c.label((x0 + W / 2, y0 + H / 2), TABLE[i][j], pos="center", size="footnotesize", gap=0)
