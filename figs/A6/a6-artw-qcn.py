"""A6, Chapter 11, fig:artw-qcn. Q[C_12] as a product of cyclotomic fields.

One box for each divisor d of 12, of width phi(d) unit squares: 1, 1, 2, 2, 2, 4, and 12 squares in all. The
program computes phi(d) by counting, builds each cyclotomic polynomial by dividing x^d - 1 by the earlier ones, and
checks that its degree is phi(d) and that the product of the six is x^12 - 1.
"""

from math import gcd

from mhb.figlib import FULL, figure

N = 12
DIVS = [d for d in range(1, N + 1) if N % d == 0]
PHI = {d: sum(1 for k in range(1, d + 1) if gcd(k, d) == 1) for d in DIVS}


def pmul(f, g):
    h = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            h[i + j] += a * b
    return h


def pdiv(f, g):
    f, q = f[:], [0] * (len(f) - len(g) + 1)
    for k in range(len(q) - 1, -1, -1):
        q[k] = f[k + len(g) - 1] // g[-1]
        for j, b in enumerate(g):
            f[k + j] -= q[k] * b
    assert not any(f)
    return q


CYC = {}
for d in DIVS:
    f = [-1] + [0] * (d - 1) + [1]
    for e in DIVS:
        if e < d and d % e == 0:
            f = pdiv(f, CYC[e])
    CYC[d] = f
    assert len(f) - 1 == PHI[d]
prod = [1]
for d in DIVS:
    prod = pmul(prod, CYC[d])
assert prod == [-1] + [0] * (N - 1) + [1]
assert [PHI[d] for d in DIVS] == [1, 1, 2, 2, 2, 4] and sum(PHI.values()) == N

FIELD = {1: r"\mathbb{Q}", 2: r"\mathbb{Q}", 3: r"\mathbb{Q}(\zeta_3)", 4: r"\mathbb{Q}(i)",
         6: r"\mathbb{Q}(\zeta_6)", 12: r"\mathbb{Q}(\zeta_{12})"}

ALT = ("A row of 12 unit squares split into six boxes of widths 1, 1, 2, 2, 2 and 4. Above the boxes are the divisors "
       "d = 1, 2, 3, 4, 6, 12, and inside them the fields Q, Q, Q of zeta 3, Q of i, Q of zeta 6 and Q of zeta 12. "
       "Below each box is its width phi of d. Boxes of the same width have the same colour.")

COLS = {1: "series1", 2: "series2", 4: "series3"}


@figure("a6-artw-qcn", size=(FULL, 1.3), alt=ALT)
def qcn(c):
    s, x = 1.0, 0.0
    for d in DIVS:
        col, w = COLS[PHI[d]], PHI[d] * s
        c.region([(x, 0), (x + w, 0), (x + w, s), (x, s)], color=col, k=0.8, edge=col)
        for k in range(1, PHI[d]):
            # the middle line stops short of the field name, which sits on it
            parts = [(0, 0.3 * s), (0.7 * s, s)] if 2 * k == PHI[d] else [(0, s)]
            for y0, y1 in parts:
                c.path([(x + k * s, y0), (x + k * s, y1)], color=col, width=0.3, dash="dotted")
        c.label((x + w / 2, s / 2), FIELD[d], pos="center", size="scriptsize")
        c.label((x + w / 2, s + 0.05), rf"d = {d}", pos="above", size="scriptsize", color=col)
        c.label((x + w / 2, -0.05), rf"\varphi(d) = {PHI[d]}", pos="below", size="scriptsize", color="muted")
        x += w
