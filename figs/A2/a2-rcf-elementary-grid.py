"""A2, Chapter 7, fig:rcf-elementary-grid. The exponents of x - 1 and x^2 + 1 in d_1, d_2, d_3 of
fig:rcf-divisibility-ladder.

A table with a row for each invariant factor and a column for each monic irreducible factor. Each cell holds an
exponent, and each nonzero cell is one elementary divisor. The method: the program factors each d_i by repeated
division by x - 1 and x^2 + 1 and checks that each column rises from top to bottom.
"""

from mhb.figlib import WIDE, figure


def mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def divmod_monic(p, q):
    p, out = list(p), [0] * max(len(p) - len(q) + 1, 0)
    while len(p) >= len(q):
        c, s = p[-1], len(p) - len(q)
        out[s] = c
        for i, b in enumerate(q):
            p[s + i] -= c * b
        p.pop()
    while p and p[-1] == 0:
        p.pop()
    return out, p


def exponent(p, q):
    e = 0
    while True:
        qu, r = divmod_monic(p, q)
        if r:
            return e
        p, e = qu, e + 1


XM1, X2P1 = [-1, 1], [1, 0, 1]
D = [XM1, mul(XM1, X2P1), mul(mul(XM1, XM1), X2P1)]
E = [[exponent(d, XM1), exponent(d, X2P1)] for d in D]
assert E == [[1, 0], [1, 1], [2, 1]]
assert all(E[i][j] <= E[i + 1][j] for i in range(2) for j in range(2))
ELEM = {(0, 0): "x - 1", (1, 0): "x - 1", (2, 0): "(x - 1)^2", (1, 1): "x^2 + 1", (2, 1): "x^2 + 1"}

ALT = ("A table with rows d1, d2, d3 and columns x minus 1 and x squared plus 1. The exponents are 1 and 0 in row "
       "d1, 1 and 1 in row d2, 2 and 1 in row d3. Each nonzero cell is shaded and names its elementary divisor: x "
       "minus 1, x minus 1, x minus 1 squared, x squared plus 1, x squared plus 1. The zero cell holds 0 and is not shaded.")

SX, SY = 1.6, 0.5


@figure("a2-rcf-elementary-grid", size=(WIDE, 1.9), alt=ALT)
def elementary_grid(c):
    for j, h in enumerate(["x - 1", "x^2 + 1"]):
        c.label(((j + 0.5) * SX, 0), h, pos="above", size="footnotesize", color="accent", gap=4)
    for i in range(3):
        c.label((0, -(i + 0.5) * SY), f"d_{i + 1}", pos="left", size="footnotesize", gap=6)
        for j in range(2):
            x0, y0 = j * SX, -i * SY
            box = [(x0, y0), (x0 + SX, y0), (x0 + SX, y0 - SY), (x0, y0 - SY)]
            if E[i][j]:
                c.region(box, color="accent")
                c.label((x0 + 0.3, y0 - SY / 2), str(E[i][j]), pos="center", size="footnotesize")
                c.label((x0 + SX - 0.1, y0 - SY / 2), ELEM[(i, j)], pos="left", size="scriptsize", color="muted")
            else:
                c.label((x0 + 0.3, y0 - SY / 2), "0", pos="center", size="footnotesize", color="muted")
    c.polygon([(0, 0), (2 * SX, 0), (2 * SX, -3 * SY), (0, -3 * SY)], color="muted", width=0.4)
    c.segment((SX, 0), (SX, -3 * SY), color="muted", width=0.4)
    for i in (1, 2):
        c.segment((0, -i * SY), (2 * SX, -i * SY), color="muted", width=0.4)
