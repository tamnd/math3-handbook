"""A10, Chapter 7, fig:lieh-casimir. The scalar of the Casimir element on V(m) for m = 0, ..., 5.

The program applies e = u d/dv, f = v d/du and h = u d/du - v d/dv to the monomials u^i v^(m-i), and it checks that
ef + fe + h^2/2 multiplies each of them by m(m + 2)/2.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure

N = 5


def e(i, j):
    return j, (i + 1, j - 1)


def f(i, j):
    return i, (i - 1, j + 1)


def casimir(i, j):
    """The factor of c on u^i v^j."""
    total = Q((i - j) ** 2, 2)
    for one, two in ((f, e), (e, f)):
        a, w = one(i, j)
        if a:
            b, back = two(*w)
            assert back == (i, j)
            total += a * b
    return total


VALUE = []
for m in range(N + 1):
    vals = {casimir(i, m - i) for i in range(m + 1)}
    assert vals == {Q(m * (m + 2), 2)}
    VALUE.append(vals.pop())

ALT = ("A chart with m from 0 to 5 on the horizontal axis. Over each m stands a vertical line with a point at the "
       "height m(m + 2)/2. The values are 0, 3/2, 4, 15/2, 12 and 35/2. The point for m = 0 lies on the axis and is "
       "colored.")
SY = 0.17


@figure("a10-lieh-casimir", size=(4.5, 2.5), alt=ALT)
def chart(c):
    c.arrow((-0.6, 0), (N + 0.8, 0), color="ink", width=0.5)
    c.label((N + 0.8, 0), "m", pos="right")
    for m, v in enumerate(VALUE):
        y = float(v) * SY
        if v:
            c.segment((m, 0), (m, y), color="muted", width=0.9)
        c.point((m, y), color="ink" if v else "accent", r=2.4)
        t = str(v.numerator) if v.denominator == 1 else rf"\tfrac{{{v.numerator}}}{{{v.denominator}}}"
        c.label((m, y), t, pos="above", color="ink" if v else "accent")
        c.label((m, -0.05), str(m), pos="below", size="small")
    c.label((1.3, 2.6), r"\tfrac12 m(m + 2)", pos="center")
