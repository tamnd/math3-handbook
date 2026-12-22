"""A9, Chapter 3, fig:nsol-lie-eigenvector. The last step of the proof of thm:nsol-lie.

A box V holds a box W, the space on which each a in the ideal K acts as lambda(a). A curved arrow of z leaves W and
comes back into W, and a dot v in W has zv = cv. The program checks the step on ex:nsol-lie-r2: L has basis x, y with
[x, y] = y, acting on itself by ad. Then K = [L, L] is the line of y, W is the kernel of ad y, the line of y, ad x maps
W into W, and v = y has ad x (v) = v, with exact fractions.
"""

from fractions import Fraction

from mhb.figlib import WIDE, figure, tint

AD_X = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(1)]]    # columns: images of x and y
AD_Y = [[Fraction(0), Fraction(0)], [Fraction(-1), Fraction(0)]]


def apply(m, v):
    return [m[0][0] * v[0] + m[0][1] * v[1], m[1][0] * v[0] + m[1][1] * v[1]]


def mul(a, b):
    return [[sum(a[r][k] * b[k][c] for k in range(2)) for c in range(2)] for r in range(2)]


BR = [[mul(AD_X, AD_Y)[r][c] - mul(AD_Y, AD_X)[r][c] for c in range(2)] for r in range(2)]
assert BR == AD_Y                                    # ad [x, y] = ad y: the bracket is respected
X, Y = [1, 0], [0, 1]
assert apply(AD_Y, Y) == [0, 0] and apply(AD_Y, X) != [0, 0]   # W = ker ad y is the line of y, lambda(y) = 0
assert apply(AD_X, Y) == Y                                     # ad x maps W into W, with eigenvalue c = 1

ALT = ("A large box V holds a smaller box W, with the words aw = lambda(a) w for a in K inside W. A curved arrow "
       "labeled z leaves W on the right and comes back into W. A dot v in W carries the label zv = cv.")


@figure("a9-nsol-lie-eigenvector", size=(WIDE, 1.9), alt=ALT)
def lie(c):
    c.rounded_rect(0, 0, 3.6, 1.6, 0.1, fill=tint("accent", 0.92), color="accent", width=0.6)
    c.rounded_rect(0.2, 0.2, 2.3, 1.35, 0.08, fill=tint("accent", 0.75), color="accent", width=0.6)
    c.label((3.45, 1.45), "V", pos="center", size="footnotesize")
    c.label((0.38, 1.2), "W", pos="center", size="footnotesize")
    c.label((1.25, 1.05), r"aw = \lambda(a) w \text{ for } a \in K", pos="center", size="footnotesize")
    c.arc((2.2, 0.62), 0.34, -110, 110, color="ink", width=0.6, arrow="->")
    c.label((2.56, 0.62), "z", pos="right", size="footnotesize")
    c.point((0.7, 0.5), "v", pos="left", color="ink")
    c.label((0.75, 0.5), "zv = cv", pos="right", size="footnotesize")
