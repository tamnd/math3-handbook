"""T2, Chapter 1, fig:nfld-cubic-integer. The lattice Z[t] with t = cbrt 10 and the points that b = (1 + t + t^2)/3 adds.

The number u + v t + w t^2 is the point (u, v, w). The ring R = Z + Z t + Z b has the three cosets 0, b and 2b of Z[t].
Left: one cell of Z[t] in an oblique view, with b and 2b on its diagonal. Right: the points along the w axis. The
program checks b^3 - b^2 - 3b - 3 = 0 and that R is closed under multiplication, with exact fractions.
"""

from fractions import Fraction as F
from itertools import product

from mhb.figlib import FULL, figure


def mul(x, y):
    c = [F(0)] * 5
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            c[i + j] += a * b
    return tuple(c[i] + (10 * c[i + 3] if i < 2 else 0) for i in range(3))


def in_r(x):
    """u + v t + w t^2 is in R when 3w is an integer k and u - k/3, v - k/3 are integers."""
    return all((c - x[2]).denominator == 1 for c in x[:2]) and (3 * x[2]).denominator == 1


B = (F(1, 3),) * 3
B2 = mul(B, B)
B3 = mul(B2, B)
assert all(p - q - 3 * r - (3 if i == 0 else 0) == 0 for i, (p, q, r) in enumerate(zip(B3, B2, B)))
GEN = [(F(1), F(0), F(0)), (F(0), F(1), F(0)), B]
assert all(in_r(mul(x, y)) for x in GEN for y in GEN)
CELL = [x for x in product([F(i, 3) for i in range(3)], repeat=3) if in_r(x)]
assert CELL == [(F(k, 3),) * 3 for k in range(3)]   # the index of Z[t] in R is 3

ALT = ("Left: a cube in an oblique view with the corners 0, 1, theta, theta squared and their sums. Its diagonal from "
       "0 carries two hollow points, b and 2b, at one third and two thirds. Right: a square grid of filled points "
       "seen from above. In each square two hollow points lie on the diagonal, with the numbers 1/3 and 2/3.")


def P(u, v, w):
    return (1.0 * u + 0.52 * v, 0.34 * v + 1.0 * w)


@figure("t2-nfld-cubic-integer", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def plot(a, b):
    for p in product((0, 1), repeat=3):
        for k in range(3):
            if p[k] == 0:
                q = tuple(1 if i == k else c for i, c in enumerate(p))
                hidden = p[1] == 1 and p[0] == 0 and p[2] == 0 or q == (0, 1, 0)
                a.segment(P(*p), P(*q), color="muted", width=0.5, dash="dashed" if hidden else "solid")
    a.segment(P(0, 0, 0), P(1, 1, 1), color="accent", width=0.7)
    for p in product((0, 1), repeat=3):
        a.point(P(*p), color="ink", r=1.9)
    for k, name, pos in ((1, "b", "above left"), (2, "2b", "below right")):
        a.point(P(k / 3, k / 3, k / 3), color="accent", hollow=True, r=2.2)
        a.label(P(k / 3, k / 3, k / 3), name, pos=pos, size="footnotesize", color="accent")
    a.label(P(0, 0, 0), "0", pos="below left", size="footnotesize")
    a.label(P(1, 0, 0), "1", pos="below right", size="footnotesize")
    a.label(P(0, 1, 0), r"\theta", pos="above right", size="footnotesize")
    a.label(P(0, 0, 1), r"\theta^2", pos="above left", size="footnotesize")
    a.label(P(1, 1, 1), r"3b", pos="above right", size="footnotesize")
    b.grid(0, 2, 0, 2)
    for u, v in product(range(3), repeat=2):
        b.point((u, v), color="ink", r=1.9)
    for u, v in product(range(2), repeat=2):
        for k, pos in ((1, "right"), (2, "left")):
            b.point((u + k / 3, v + k / 3), color="accent", hollow=True, r=2.2)
            b.label((u + k / 3, v + k / 3), rf"\frac{{{k}}}{{3}}", pos=pos, size="footnotesize", color="accent")
    b.label((0, 0), "0", pos="below left", size="footnotesize")
    b.label((1, 0), "1", pos="below", size="footnotesize")
    b.label((0, 1), r"\theta", pos="left", size="footnotesize")
