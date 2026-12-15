"""S13, Chapter 1, fig:ask-two-classes. Class A has 30 pupils and 12 of them walk; class B has 20 pupils and 10
of them walk. (a) The counts make class A look ahead. (b) The percents show that class B has the larger part."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s13 import histogram, plane

A, B = (12, 30), (10, 20)


@figure("s13-ask-two-classes", size=(FULL, 2.4), alt="Two bar graphs. (a) The number of pupils who walk: class A 12, class B 10. (b) The percent of each class that walks: class A 40 percent, class B 50 percent.")
def two_classes(c):
    pa, pb = Fraction(100 * A[0], A[1]), Fraction(100 * B[0], B[1])
    assert (pa, pb) == (40, 50)
    P = plane(c, 0, 4, 0, 14, ux=0.5, uy=0.12, xstep=4, ystep=2, numbers=False, names=("", "pupils"))
    for k in range(2, 15, 2):
        c.label(P((0, k)), str(k), pos="left", size="scriptsize", gap=2)
    for i, (name, n) in enumerate((("A", A[0]), ("B", B[0]))):
        histogram(c, P, [2 * i + 0.5, 2 * i + 1.5], [n], labels=True)
        c.text(P((2 * i + 1, 0)), "class " + name, pos="below", size="footnotesize", gap=2)
    c.text(P((2, -4)), "(a) how many walk", pos="below", size="footnotesize")
    Q = plane(c, 0, 4, 0, 60, ux=0.5, uy=0.028, xstep=4, ystep=10, numbers=False, names=("", "percent"),
              at=(3.1, 0))
    for k in range(10, 61, 10):
        c.label(Q((0, k)), str(k), pos="left", size="scriptsize", gap=2)
    for i, (name, v) in enumerate((("A", pa), ("B", pb))):
        histogram(c, Q, [2 * i + 0.5, 2 * i + 1.5], [v], labels=True)
        c.text(Q((2 * i + 1, 0)), "class " + name, pos="below", size="footnotesize", gap=2)
    c.text(Q((2, -17)), "(b) what part walks", pos="below", size="footnotesize")
