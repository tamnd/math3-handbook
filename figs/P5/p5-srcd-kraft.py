"""P5, Chapter 5, fig:srcd-kraft. Code words as intervals of the unit interval.

The left ends come from the proof of Kraft's inequality: the lengths in increasing order, side by side. The program
computes the digits of each left end and checks that both sums are 1.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint


def intervals(lengths, d):
    left, out = Fraction(0), []
    for n in lengths:
        k = left * d ** n
        assert k.denominator == 1
        word = "".join(str(int(k) // d ** (n - 1 - i) % d) for i in range(n))
        out.append((left, left + Fraction(1, d ** n), word))
        left += Fraction(1, d ** n)
    assert left == 1
    return out


TWO, THREE = intervals([1, 2, 3, 3], 2), intervals([1, 1, 2, 2, 2], 3)
assert [w for _, _, w in TWO] == ["0", "10", "110", "111"]
assert [w for _, _, w in THREE] == ["0", "1", "20", "21", "22"]
WIDE, TALL = 12.0, 0.7


def row(c, y, pieces, name):
    c.label((-0.15, y + TALL / 2), name, pos="left", size="footnotesize")
    for i, (a, b, word) in enumerate(pieces):
        x0, x1 = WIDE * float(a), WIDE * float(b)
        c.polygon([(x0, y), (x1, y), (x1, y + TALL), (x0, y + TALL)], color="ink", width=0.8,
                  fill=tint("accent", 0.85 if i % 2 == 0 else 0.6))
        c.label(((x0 + x1) / 2, y + TALL / 2), r"\mathtt{" + word + "}", pos="center")
    for x in [a for a, _, _ in pieces] + [Fraction(1)]:
        c.segment((WIDE * float(x), y - 0.1), (WIDE * float(x), y), color="ink", width=0.6)
        name = str(x.numerator) if x.denominator == 1 else rf"\frac{{{x.numerator}}}{{{x.denominator}}}"
        c.label((WIDE * float(x), y - 0.1), name, pos="below", size="footnotesize")


ALT = ("Two bars of the same length for the unit interval. The upper bar, for two digits, is cut at one half, three "
       "quarters and seven eighths. Its pieces have the words 0, 10, 110 and 111. The lower bar, for three digits, is "
       "cut at one third, two thirds, seven ninths and eight ninths. Its pieces have the words 0, 1, 20, 21 and 22.")


@figure("p5-srcd-kraft", size=(FULL, 1.6), alt=ALT)
def kraft(c):
    row(c, 1.8, TWO, "D = 2")
    row(c, 0.0, THREE, "D = 3")
