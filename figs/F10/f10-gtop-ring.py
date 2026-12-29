"""F10, Chapter 2, fig:gtop-ring. The cover of Z by Z[1/2] and Z[1/3], and an element glued from two fractions.

Since 3 - 2 = 1, the elements 2 and 3 generate the unit ideal, so Z -> Z[1/2] and Z -> Z[1/3] form a cover in the
site of rings. The fractions 6/2 and 9/3 have the same image in Z[1/6], so they match; they glue to the integer 3.
The program checks 3 - 2 = 1, the equal images, and, for all fractions a/2^k and b/3^m with |a|, |b| <= 200 and
k, m <= 3, that equal values are integers.
"""

from fractions import Fraction

from mhb.figlib import figure

from _gtop import Diagram

assert 3 * 1 + 2 * (-1) == 1
x, y = Fraction(6, 2), Fraction(9, 3)
assert x == y == 3
twos = {Fraction(a, 2 ** k) for a in range(-200, 201) for k in range(4)}
threes = {Fraction(b, 3 ** m) for b in range(-200, 201) for m in range(4)}
assert all(q.denominator == 1 for q in twos & threes)
assert len(twos & threes) == 401

ALT = ("A diamond of four rings with arrows from left to right. Left: 3 in Z. Top: 6/2 in Z[1/2]. Bottom: 9/3 in "
       "Z[1/3]. Right: 3 in Z[1/6]. Arrows go from Z to the two middle rings and from each of them to Z[1/6].")


@figure("f10-gtop-ring", size=(4.2, 1.5), alt=ALT)
def ring(c):
    d = Diagram(c, size="footnotesize", label_size="footnotesize")
    d.obj("Z", (0.0, 0.0), r"3 \in \mathbb{Z}")
    d.obj("Z2", (1.9, 0.65), r"6/2 \in \mathbb{Z}[1/2]")
    d.obj("Z3", (1.9, -0.65), r"9/3 \in \mathbb{Z}[1/3]")
    d.obj("Z6", (3.8, 0.0), r"3 \in \mathbb{Z}[1/6]")
    d.arr("Z", "Z2")
    d.arr("Z", "Z3")
    d.arr("Z2", "Z6")
    d.arr("Z3", "Z6")
