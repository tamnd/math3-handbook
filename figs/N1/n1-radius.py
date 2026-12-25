"""N1, Chapter 15, fig:ps-radius. The intervals of convergence of four power series with radius 1.

Four number lines, from the top: sum x^n, sum x^n/n, sum (-1)^(n+1) x^n/n and sum x^n/n^2. On each line the open
interval (-1, 1) is drawn thick: there the series converges absolutely. At the end points -1 and 1 a filled point
marks convergence and a hollow point divergence: none, only -1, only 1, and both. The method: the program decides
the end points with the tests of Chapter 4 (terms that do not tend to 0, the harmonic series, the alternating
series test, the p-series with p = 2) and checks the decisions with partial sums.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

ROWS = [
    ("\\sum x^n", lambda n: 1, False, False),
    ("\\sum \\frac{x^n}{n}", lambda n: Fraction(1, n), True, False),
    ("\\sum \\frac{(-1)^{n+1} x^n}{n}", lambda n: Fraction((-1) ** (n + 1), n), False, True),
    ("\\sum \\frac{x^n}{n^2}", lambda n: Fraction(1, n * n), True, True),
]


def partial(c, x, n):
    return sum(float(c(k)) * x ** k for k in range(1, n + 1))


# convergence: the sums at 2000, 2001 and 4000 terms are close; divergence: they are not
for name, c, left, right in ROWS:
    for x, ok in ((-1, left), (1, right)):
        v = [partial(c, x, n) for n in (2000, 2001, 4000)]
        assert (max(v) - min(v) < 1e-3) == ok, (name, x)

ALT = ("Four horizontal number lines from -2 to 2, one for each of the series with the terms x^n, x^n/n, (-1)^(n+1) "
       "x^n/n and x^n/n^2, from top to bottom. On each line the part between -1 and 1 is thick. At -1 and 1 there "
       "are small circles: on the first line both are open, on the second the circle at -1 is filled, on the third "
       "the circle at 1 is filled, and on the fourth both are filled.")


@figure("n1-radius", size=(FULL, 1.5), alt=ALT)
def radius(c):
    for i, (name, _, left, right) in enumerate(ROWS):
        y = -0.4 * i
        c.path([(-2, y), (2, y)], color="ink", width=style.AXIS, arrow="<->")
        for t in (-1, 0, 1):
            c.tick((t, y), (0, 1), length=3.0)
        c.segment((-1, y), (1, y), color="accent", width=2.2)
        c.point((-1, y), r=2.0, color="accent", hollow=not left)
        c.point((1, y), r=2.0, color="accent", hollow=not right)
        c.label((-2.15, y), name, pos="left", size="footnotesize", gap=2)
    yb = -0.4 * (len(ROWS) - 1)
    for t in (-1, 0, 1):
        c.label((t, yb), str(t), pos="below", size="footnotesize", gap=4)
