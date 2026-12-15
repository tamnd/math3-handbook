"""The data of S13 Chapter 5: box plots. Imported only by the figures of the chapter."""

from fractions import Fraction

from _s13 import five

JUMP_A = [128, 135, 140, 142, 145, 148, 150, 152, 155, 158, 160, 163, 165, 170, 182]
JUMP_B = [118, 125, 130, 132, 135, 136, 138, 140, 141, 143, 145, 148, 150, 155, 160]
BOOKS = [2, 4, 5, 5, 7, 8, 10, 12, 12, 15, 21]
SAME_A = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
SAME_B = [0, 2, 2, 2, 2, 5, 8, 8, 8, 8, 10]
PUZZLE = [4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 10, 22]


def fences(xs):
    """The lower and the upper fence of the 1.5 x IQR rule."""
    _, q1, _, q3, _ = five(xs)
    d = Fraction(3, 2) * (q3 - q1)
    return q1 - d, q3 + d


def whiskers(xs):
    """The five numbers of a box plot with outliers: the whiskers end at the least and the greatest value inside
    the fences. Gives back these five numbers and the list of outliers."""
    lo_f, hi_f = fences(xs)
    _, q1, md, q3, _ = five(xs)
    inside = [Fraction(x) for x in xs if lo_f <= x <= hi_f]
    out = [x for x in xs if not lo_f <= x <= hi_f]
    return (min(inside), q1, md, q3, max(inside)), out
