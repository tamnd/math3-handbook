"""S17, Chapter 7, fig:pdiv-opening (index.md).

Long division of p(x) = x^3 - 2x^2 - 5x + 6 by x - 3 and by x - 2, set out as for whole numbers.
(a) The quotient is x^2 + x - 2 and the remainder is 0. (b) The quotient is x^2 - 5 and the remainder is -4.
Each step divides the leading term, multiplies the divisor, and subtracts the whole product.
"""
from fractions import Fraction as F

from mhb.figlib import FULL, figure

P = [1, -2, -5, 6]          # coefficients of x^3, x^2, x, 1


def longdiv(p, a):
    """Divide p (coefficients from the top power) by x - a. Return the quotient, the remainder and the rows of
    the layout: ("prod", terms) for each product and ("diff", terms) for each new running remainder, where
    terms is a list of (coefficient, power)."""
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
    rem = r.get(0, F(0))
    return q, rem, rows


def ev(coef, x):
    return sum(c * x ** k for k, c in coef.items())


for a, qq, rr in ((3, {2: 1, 1: 1, 0: -2}, 0), (2, {2: 1, 0: -5}, -4)):
    q, rem, rows = longdiv(P, a)
    assert {k: v for k, v in q.items() if v != 0} == qq and rem == rr
    for x in range(-3, 6):     # p = (x - a) q + r at many points
        assert x ** 3 - 2 * x ** 2 - 5 * x + 6 == (x - a) * ev(q, x) + rem

W, H = 1.15, 0.62           # column width for one power, row height


def term(c, k, first):
    c = int(c)
    mag = abs(c)
    body = ("" if mag == 1 and k > 0 else str(mag)) + ("" if k == 0 else "x" if k == 1 else f"x^{k}")
    if first:
        return ("-" if c < 0 else "") + body
    return ("-\\," if c < 0 else "+\\,") + body


def row(cv, terms, y, color="ink"):
    for i, (c, k) in enumerate(terms):
        cv.label(((3 - k) * W, y), term(c, k, i == 0), pos="center", size="footnotesize", color=color)


def layout(cv, a):
    q, rem, rows = longdiv(P, a)
    qt = [(v, k) for k, v in sorted(q.items(), reverse=True) if v != 0]
    row(cv, qt, H)
    row(cv, [(c, 3 - i) for i, c in enumerate(P)], 0)
    cv.segment((-0.45, H / 2), (3.45 * W, H / 2), width=0.5)
    cv.segment((-0.45, H / 2), (-0.45, -H / 2), width=0.5)
    cv.label((-0.5, 0), f"x - {a}", pos="left", size="footnotesize")
    y = 0
    for i, (kind, terms) in enumerate(rows):
        y -= H
        last = i == len(rows) - 1
        row(cv, terms, y, color="accent" if last else "ink")
        if kind == "prod":
            x0 = (3 - terms[0][1]) * W - 0.4
            cv.segment((x0, y - H / 2), (3.45 * W, y - H / 2), width=0.4)
    return y


@figure("s17-pdiv-opening", size=(FULL, 2.7), panels=2, alt="Two long divisions set out as for whole numbers. On the left, x cubed minus 2x squared minus 5x plus 6 divided by x minus 3: the quotient x squared plus x minus 2 stands on top, and the last line, the remainder, is 0. On the right, the same polynomial divided by x minus 2: the quotient is x squared minus 5, and the remainder is minus 4.")
def opening(a, b):
    ya = layout(a, 3)
    yb = layout(b, 2)
    b.segment((0, ya), (0.01, ya), color="white")   # same height for both panels
    a.caption = "by $x - 3$: remainder $0$"
    b.caption = "by $x - 2$: remainder $-4$"
