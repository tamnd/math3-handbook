"""A2, Chapter 11, fig:tp-pure-vs-sum. Pure tensors are the tables of rank 1; a sum of two of them may or may not be.

(a) v (x) w for v = (1, 2, 3) and w = (1, 0, -1, 2): rank 1. (b) e1 (x) f1 + e2 (x) f2: rank 2, so not pure. (c)
e1 (x) f1 + e1 (x) f2 = e1 (x) (f1 + f2): a sum that is pure again. The program computes each table and its rank in
exact fractions and checks the ranks 1, 2 and 1.
"""

from tpkit import add, by_size, outer, rank, table

from mhb.figlib import FULL, figure

E1, E2 = (1, 0, 0), (0, 1, 0)
F1, F2 = (1, 0, 0, 0), (0, 1, 0, 0)
TA = outer((1, 2, 3), (1, 0, -1, 2))
TB = add(outer(E1, F1), outer(E2, F2))
TC = add(outer(E1, F1), outer(E1, F2))
assert (rank(TA), rank(TB), rank(TC)) == (1, 2, 1)
assert TC == outer(E1, (1, 1, 0, 0))

ALT = ("Three tables of three rows and four columns. The first has rows 1 0 -1 2, 2 0 -2 4, 3 0 -3 6, each a multiple "
       "of the first. The second has a 1 in the first two diagonal places and zeros elsewhere. The third has 1 1 0 0 "
       "in the first row and zeros elsewhere.")


@figure("a2-tp-pure-vs-sum", size=(FULL, 1.45), panels=3, alt=ALT)
def pure_vs_sum(a, b, c):
    table(a, TA, 0, 0, fill=by_size(6), size="footnotesize")
    a.caption = r"$v \otimes w$, rank 1"
    table(b, TB, 0, 0, fill=by_size(1), size="footnotesize")
    b.caption = r"$e_1 \otimes f_1 + e_2 \otimes f_2$, rank 2"
    table(c, TC, 0, 0, fill=by_size(1), size="footnotesize")
    c.caption = r"$e_1 \otimes (f_1 + f_2)$, rank 1"
