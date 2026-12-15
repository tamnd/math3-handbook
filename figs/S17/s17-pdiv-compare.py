"""S17, Chapter 7, fig:pdiv-compare (03-pdiv-synthetic.md).

The same division, 2x^3 - 5x^2 + x - 4 by x - 3, twice. (a) Long division: the leading coefficients of the
running remainders are 2, 1, 4 and the remainder is 8. (b) Synthetic division keeps only these numbers.
"""
from fractions import Fraction as F

from mhb.figlib import FULL, figure

P = [2, -5, 1, -4]
A = 3


def longdiv(p, a):
    n = len(p) - 1
    r = {n - i: F(c) for i, c in enumerate(p)}
    q = {}
    rows = []
    while True:
        top = max((k for k, v in r.items() if v != 0), default=None)
        if top is None or top < 1:
            break
        m = r[top]
        q[top - 1] = m
        prod = {top: m, top - 1: -a * m}
        rows.append(("prod", [(prod[top], top), (prod[top - 1], top - 1)]))
        for k, v in prod.items():
            r[k] = r.get(k, 0) - v
        rows.append(("diff", [(r[k], k) for k in sorted(r, reverse=True) if k < top and r[k] != 0] or [(0, 0)]))
    return q, r.get(0, F(0)), rows


Q, REM, ROWS = longdiv(P, A)
assert [Q[k] for k in (2, 1, 0)] == [2, 1, 4] and REM == 8
B = [P[0]]
for c in P[1:]:
    B.append(c + A * B[-1])
assert B == [2, 1, 4, 8]

W, H = 1.15, 0.62


def term(c, k, first):
    c = int(c)
    mag = abs(c)
    body = ("" if mag == 1 and k > 0 else str(mag)) + ("" if k == 0 else "x" if k == 1 else f"x^{k}")
    if first:
        return ("-" if c < 0 else "") + body
    return ("-\\," if c < 0 else "+\\,") + body


@figure("s17-pdiv-compare", size=(FULL, 2.9), panels=2, share=False, alt="Two panels. On the left, the long division of 2x cubed minus 5x squared plus x minus 4 by x minus 3, in seven lines; the leading coefficients 2, 1, 4 of the running remainders and the last line 8 are marked. On the right, the synthetic division of the same polynomial by x minus 3, with the bottom row 2, 1, 4, 8 marked in the same way.")
def compare(a, b):
    qt = [(Q[k], k) for k in (2, 1, 0)]
    for i, (c, k) in enumerate(qt):
        a.label(((3 - k) * W, H), term(c, k, i == 0), pos="center", size="footnotesize")
    for i, c in enumerate(P):
        a.label((i * W, 0), term(c, 3 - i, i == 0), pos="center", size="footnotesize", color="accent" if i == 0 else "ink")
    a.segment((-0.45, H / 2), (3.45 * W, H / 2), width=0.5)
    a.segment((-0.45, H / 2), (-0.45, -H / 2), width=0.5)
    a.label((-0.5, 0), f"x - {A}", pos="left", size="footnotesize")
    y = 0
    for j, (kind, terms) in enumerate(ROWS):
        y -= H
        for i, (c, k) in enumerate(terms):
            lead = kind == "diff" and i == 0
            col = "accent" if lead else "ink"
            a.label(((3 - k) * W, y), term(c, k, i == 0), pos="center", size="footnotesize", color=col)
        if kind == "prod":
            x0 = (3 - terms[0][1]) * W - 0.4
            a.segment((x0, y - H / 2), (3.45 * W, y - H / 2), width=0.4)
    a.caption = "long division"
    b.label((-0.75, 0), str(A), pos="center", size="footnotesize")
    b.segment((-0.4, 0.35), (-0.4, -1.0), width=0.5)
    b.segment((-0.4, -1.0), (3 * W + 0.45, -1.0), width=0.5)
    for i in range(4):
        b.label((i * W, 0), str(P[i]), pos="center", size="footnotesize")
        if i:
            b.label((i * W, -H), str(A * B[i - 1]), pos="center", size="footnotesize", color="muted")
        b.label((i * W, -1.45), str(B[i]), pos="center", size="footnotesize", color="accent")
    b.segment((0, y), (0.01, y), color="white")
    b.caption = "synthetic division"
