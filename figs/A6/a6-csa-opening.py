"""A6, Chapter 13, fig:csa-opening. The Brauer group of R: the two classes [R] and [H] and their product table.

Left: two points [R] and [H]. Under [R] stand the rings M_n(R) of dimension n^2, under [H] the rings M_n(H) of dimension
4 n^2, for n = 1, 2, 3. Right: the table of [A][B] = [A (x) B] for A, B in {R, H}, which is the table of Z/2 with [R]
as 0. The program models a real central simple algebra M_n(D) by the pair (n, d) with d = 1 for R and d = 2 for H
(the degree of D), checks the dimensions n^2 d^2, and multiplies by the rule M_m(D) (x) M_n(D') = M_{mn}(D (x) D')
with R (x) R = R, R (x) H = H and H (x) H = M_4(R). It checks that the dimensions multiply, that the product of the
classes depends only on the classes, and that the table is that of Z/2.
"""

from itertools import product

from mhb.figlib import FULL, figure

NAME = {1: r"\mathbb{R}", 2: r"\mathbb{H}"}


def dim(alg):
    n, d = alg
    return n * n * d * d


def tensor(x, y):
    (m, d), (n, e) = x, y
    if d == 2 and e == 2:
        return (4 * m * n, 1)          # H (x) H = M_4(R)
    return (m * n, max(d, e))


def cls(alg):
    return alg[1]


ALGS = [(n, d) for n in (1, 2, 3) for d in (1, 2)]
for x, y in product(ALGS, repeat=2):
    assert dim(tensor(x, y)) == dim(x) * dim(y)
for x, x2, y in product(ALGS, repeat=3):
    if cls(x) == cls(x2):
        assert cls(tensor(x, y)) == cls(tensor(x2, y))
TABLE = {(d, e): cls(tensor((1, d), (1, e))) for d in (1, 2) for e in (1, 2)}
assert TABLE == {(1, 1): 1, (1, 2): 2, (2, 1): 2, (2, 2): 1}
assert [dim((n, 1)) for n in (1, 2, 3)] == [1, 4, 9] and [dim((n, 2)) for n in (1, 2, 3)] == [4, 16, 36]

ALT = ("Left: two points side by side, labelled [R] and [H], the second in the accent colour. Under [R] a column "
       "lists R, M 2 of R and M 3 of R with dimensions 1, 4 and 9; under [H] a column lists H, M 2 of H and M 3 of H "
       "with dimensions 4, 16 and 36. Right: a 2 by 2 table with rows and columns [R] and [H]. The entries are [R], "
       "[H] in the first row and [H], [R] in the second, so [H] times [H] is [R].")

def ring(n, d):
    return NAME[d] if n == 1 else rf"M_{n}({NAME[d]})"


@figure("a6-csa-opening", size=(FULL, 2.0), alt=ALT)
def opening(c):
    for k, d in enumerate((1, 2)):
        x = 1.6 * k
        col = "accent" if d == 2 else "ink"
        c.point((x, 0), rf"[{NAME[d]}]", pos="above", color=col)
        for n in (1, 2, 3):
            c.label((x, -0.45 * n), rf"{ring(n, d)}\ ({dim((n, d))})", pos="center", size="footnotesize",
                    color=col)
    W, H, x0, y0 = 0.9, 0.5, 4.3, 0.2
    c.label((x0 - 0.45, y0 + 0.3), r"\otimes", pos="center", size="footnotesize")
    for k, d in enumerate((1, 2)):
        c.label((x0 + (k + 0.5) * W, y0 + 0.3), rf"[{NAME[d]}]", pos="center", size="footnotesize")
        c.label((x0 - 0.45, y0 - (k + 0.5) * H), rf"[{NAME[d]}]", pos="center", size="footnotesize")
    for (i, d), (j, e) in product(enumerate((1, 2)), repeat=2):
        bx, by = x0 + j * W, y0 - (i + 1) * H
        box = [(bx, by), (bx + W, by), (bx + W, by + H), (bx, by + H)]
        if TABLE[(d, e)] == 2:
            c.region(box, color="accent")
        c.path(box, closed=True, color="muted", width=0.5)
        c.label((bx + W / 2, by + H / 2), rf"[{NAME[TABLE[(d, e)]]}]", pos="center", size="footnotesize", gap=0)
