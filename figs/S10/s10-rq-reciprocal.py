"""S10, Chapter 9, fig:rq-reciprocal. Reciprocals on the number line: 2 and 1/2, and -2 and -1/2, are joined by
arches. A number and its reciprocal have the same sign, so the arch never crosses 0; 1 and -1 are their own
reciprocals."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s10 import dot, signed_line

U = 1.0
PAIRS = [Fraction(2), Fraction(-2), Fraction(3), Fraction(-3)]


def arch(c, X, a, b, h):
    xa, xb = X(a), X(b)
    pts = [(xa + (xb - xa) * t, 0.1 + 4 * h * t * (1 - t)) for t in [k / 40 for k in range(41)]]
    c.path(pts, color="accent", width=0.9)


@figure("s10-rq-reciprocal", size=(FULL, 1.9), alt="A number line from -3 to 3. Arches join 2 with one half, 3 with one third, -2 with minus one half and -3 with minus one third. Dots at 1 and -1 stand alone. No arch crosses 0.")
def reciprocal(c):
    X = signed_line(c, -3, 3, unit=U)
    for v in PAIRS:
        r = 1 / v
        assert v * r == 1 and (v < 0) == (r < 0)
        arch(c, X, v, r, 0.95 if abs(v) == 3 else 0.45)
        dot(c, X, v)
        lab = ("-" if r < 0 else "") + r"\tfrac{1}{" + str(abs(v)) + "}"
        dot(c, X, r)
        c.label((X(r), 0), lab, pos="below", size="footnotesize", gap=3.2 if abs(v) == 3 else 13)
    for v in (1, -1):
        dot(c, X, v, hollow=True)
