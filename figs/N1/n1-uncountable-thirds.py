"""N1, Chapter 1, fig:reals-uncountable-thirds. Cantor's nested intervals that miss each term of a list.

The list begins 0.2, 0.5, 0.35, 0.39. Row k shows the interval I_{k-1} stretched to the full width and cut into
three closed thirds; the point x_k is a dot, and the leftmost third that misses x_k is drawn thick in colour. Dashed
lines carry the kept third down to the next row, where it is stretched again. The method: the program runs the
construction with exact fractions and checks that each kept third misses its point and has a third of the length.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

XS = [Fraction(1, 5), Fraction(1, 2), Fraction(7, 20), Fraction(39, 100)]
ROWS = []
lo, hi = Fraction(0), Fraction(1)
for x in XS:
    h = (hi - lo) / 3
    j = next(j for j in range(3) if not (lo + j * h <= x <= lo + (j + 1) * h))
    ROWS.append((lo, hi, x, j))
    lo, hi = lo + j * h, lo + (j + 1) * h
assert [j for *_, j in ROWS] == [1, 0, 1, 0]
assert (lo, hi) == (Fraction(30, 81), Fraction(31, 81))
W, DY = 6.0, 0.9


def frac(t):
    return rf"\tfrac{{{t.numerator}}}{{{t.denominator}}}" if t.denominator > 1 else str(t)


ALT = ("Four rows. Each row is an interval cut into three equal parts by small ticks, with a dot for one point of "
       "the list and one third drawn thick in colour: the leftmost third that does not contain the dot. Dashed "
       "lines lead from the ends of the coloured third to the ends of the next row, which shows that third enlarged. "
       "The rows begin with [0, 1], then [1/3, 2/3], then [1/3, 4/9], then [10/27, 11/27].")


@figure("n1-uncountable-thirds", size=(FULL, 2.3), alt=ALT)
def thirds(c):
    for k, (lo, hi, x, j) in enumerate(ROWS):
        y = -k * DY
        X = lambda t, lo=lo, hi=hi: float((t - lo) / (hi - lo)) * W  # noqa: E731
        c.path([(0, y), (W, y)], color="ink", width=style.VECTOR)
        for i in range(4):
            c.tick((i * W / 3, y), (0, 1), length=4.0)
        c.path([(j * W / 3, y), ((j + 1) * W / 3, y)], color="accent", width=style.CURVE * 1.8)
        c.point((X(x), y), r=2.0)
        c.label((X(x), y), rf"x_{k + 1} = {float(x):g}", pos="above", size="footnotesize", gap=3)
        c.label((0, y), frac(lo), pos="left", size="footnotesize", gap=4)
        c.label((W, y), frac(hi), pos="right", size="footnotesize", gap=4)
        c.label((W + 0.95, y), rf"I_{k}", pos="right", size="footnotesize", color="muted")
        if k + 1 < len(ROWS):
            c.helper((j * W / 3, y - 0.05), (0, y - DY + 0.05))
            c.helper(((j + 1) * W / 3, y - 0.05), (W, y - DY + 0.05))
