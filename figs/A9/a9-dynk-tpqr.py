"""A9, Chapter 9, fig:dynk-tpqr. The tree T_{5,3,2} and the pairs (p, q) for the trees T_{p,q,2}.

The program computes the determinant of the matrix of T_{p,q,2} with exact fractions for 2 <= q <= p <= 9 and checks the
formula pqr (1/p + 1/q + 1/r - 1). The dots are the pairs with 1/p + 1/q + 1/2 > 1, and the circles those with equality.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure, tint


def det(m):
    m, d = [[Fraction(x) for x in r] for r in m], Fraction(1)
    for k in range(len(m)):
        if m[k][k] == 0:
            assert k == len(m) - 1
            return Fraction(0)
        d *= m[k][k]
        for r in m[k + 1:]:
            t = r[k] / m[k][k]
            r[:] = [x - t * y for x, y in zip(r, m[k])]
    return d


def tree(p, q, r):
    """The matrix of T_{p,q,r}. The arms come first, each from its end, and the common vertex comes last."""
    n = p + q + r - 2
    c = [[2 if i == j else 0 for j in range(n)] for i in range(n)]
    start = 0
    for arm in (p - 1, q - 1, r - 1):
        for k in range(arm):
            i, j = start + k, start + k + 1 if k < arm - 1 else n - 1
            c[i][j] = c[j][i] = -1
        start += arm
    return c


PAIRS = [(p, q) for p in range(2, 10) for q in range(2, 6) if q <= p]
SUM = {(p, q): Fraction(1, p) + Fraction(1, q) + Fraction(1, 2) for p, q in PAIRS}
for p, q in PAIRS:
    if SUM[p, q] >= 1:
        assert det(tree(p, q, 2)) == 2 * p * q * (SUM[p, q] - 1)
INSIDE = [x for x in PAIRS if SUM[x] > 1]
CURVE = [x for x in PAIRS if SUM[x] == 1]
assert CURVE == [(4, 4), (6, 3)]
assert INSIDE == [(2, 2), (3, 2), (3, 3), (4, 2), (4, 3), (5, 2), (5, 3), (6, 2), (7, 2), (8, 2), (9, 2)]
NAME = {(p, 2): f"D_{{{p + 2}}}" for p in range(2, 10)} | {(3, 3): "E_6", (4, 3): "E_7", (5, 3): "E_8"}

ALT = ("(a) A tree with eight vertices. From the common vertex an arm goes to the right, one to the left and one down. "
       "Braces mark them with p = 5, q = 3 and r = 2, and each brace includes the common vertex. (b) Axes p from 2 to 9 "
       "and q from 2 to 5. The region under the curve 1/p + 1/q = 1/2 and under the line p = q is colored. The dots "
       "(2, 2) to (9, 2) have the names D_4 to D_11, and (3, 3), (4, 3) and (5, 3) are E_6, E_7 and E_8. Circles lie on "
       "the curve at (4, 4) and (6, 3).")


@figure("a9-dynk-tpqr", size=(FULL, 2.2), alt=ALT)
def tpqr(c):
    c.view(-10.3, 9.35, -0.1, 6.6)
    # (a) the tree, with the common vertex z
    z, s = (-7.35, 3.9), 0.95
    arms = [[(z[0] + s * k, z[1]) for k in range(5)], [(z[0] - s * k, z[1]) for k in range(3)], [z, (z[0], z[1] - s)]]
    assert [len(a) for a in arms] == [5, 3, 2] and len({p for a in arms for p in a}) == 8
    for a in arms:
        for u, v in zip(a, a[1:]):
            c.segment(u, v)
    for p in {p for a in arms for p in a}:
        c.point(p, hollow=p != z, r=2.4, color="accent" if p == z else "ink")
    c.brace((z[0] - 0.12, z[1] + 0.4), (arms[0][-1][0] + 0.12, z[1] + 0.4), "p = 5", size="footnotesize")
    c.brace((arms[1][-1][0] - 0.12, z[1] + 1.35), (z[0] + 0.12, z[1] + 1.35), "q = 3", size="footnotesize")
    c.brace((z[0] + 0.4, z[1] + 0.12), (z[0] + 0.4, z[1] - s - 0.12), "r = 2", size="footnotesize")
    c.text((-6.5, 0.2), "(a)", size="footnotesize")
    # (b) the pairs (p, q)
    o = lambda p, q: (p - 0.9, q)
    top = 9.4
    bound = [(4 + k * (top - 4) / 60) for k in range(61)]
    curve = [o(p, 2 * p / (p - 2)) for p in bound]
    c.polygon([o(2, 2), o(4, 4)] + curve[1:] + [o(top, 2)], fill=tint("accent", 0.85), color=None)
    c.segment(o(2, 2), o(4.9, 4.9), color="muted", width=0.5, dash="dashed")
    c.curve([o(p / 10, 2 * (p / 10) / (p / 10 - 2)) for p in range(34, 95)], width=1.1)
    c.arrow((0.35, 1.1), (9.0 - 0.2, 1.1), width=0.5)
    c.arrow((0.35, 1.1), (0.35, 5.75), width=0.5)
    c.label((8.8, 1.1), "p", pos=0, size="footnotesize")
    c.label((0.35, 5.75), "q", pos=0, size="footnotesize")
    for p in range(2, 10):
        c.tick((o(p, 0)[0], 1.1), (0, 1))
        c.label((o(p, 0)[0], 1.1), str(p), pos=-90, size="scriptsize", gap=3)
    for q in range(2, 6):
        c.tick((0.35, q), (1, 0))
        c.label((0.35, q), str(q), pos=180, size="scriptsize", gap=3)
    for x in INSIDE:
        c.point(o(*x), NAME[x], pos=-90, r=1.8, size="scriptsize")
    for x in CURVE:
        c.point(o(*x), hollow=True, r=2.2, color="accent")
        c.label(o(*x), f"({x[0]}, {x[1]})", pos=8 if x == (4, 4) else 35, size="scriptsize", gap=4)
    c.label(o(4.75, 4.75), "p = q", pos=0, size="scriptsize", color="muted", gap=4)
    c.label(o(7.3, 2.9), r"\tfrac1p + \tfrac1q + \tfrac12 = 1", pos=55, size="scriptsize", color="accent", gap=4)
    c.text((4.6, 0.2), "(b)", size="footnotesize")
