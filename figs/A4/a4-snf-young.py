"""A4, Chapter 9, fig:snf-young. The elementary divisors p^3, p^2, p^2, p as rows of boxes.

The row i has e_i boxes, and the column k has c_k(p) = #{i : e_i >= k} boxes, which is the dimension of
p^{k-1} T / p^k T over R/(p) in the proof of thm:snf-uniqueness. The program checks c = (4, 3, 1) and that the rows
can be read back from the columns (the conjugate of the conjugate partition is the partition).
"""

from mhb.figlib import FULL, figure

E = [3, 2, 2, 1]
C = [sum(1 for e in E if e >= k) for k in range(1, max(E) + 1)]
assert C == [4, 3, 1]
assert [sum(1 for c in C if c >= i) for i in range(1, len(E) + 1)] == E
assert sum(E) == sum(C) == 8

ALT = ("Four left-aligned rows of boxes, with 3, 2, 2 and 1 boxes, labelled p^3, p^2, p^2 and p on the left. Under the "
       "three columns are their heights c1 = 4, c2 = 3 and c3 = 1.")

S = 0.34


@figure("a4-snf-young", size=(FULL * 0.5, 1.95), alt=ALT)
def young(c):
    for i, e in enumerate(E):
        y = -(i + 1) * S
        name = "p" if e == 1 else f"p^{e}"
        c.label((-0.1, y + S / 2), name, pos="left", size="footnotesize")
        for j in range(e):
            x = j * S
            c.region([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color="accent")
            c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="ink", width=0.5)
    for k, n in enumerate(C):
        c.label((k * S + S / 2, -len(E) * S - 0.06), f"c_{k + 1} = {n}", pos="below", size="scriptsize",
                color="accent")
