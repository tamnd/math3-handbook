"""A8, Chapter 3, fig:chor-orthogonality. The character table of S_3 and the matrix of its inner products.

The program lists the six permutations of {1, 2, 3}, computes the class sizes 1, 3, 2 and the three irreducible
characters 1, sgn and chi = (fixed points) - 1 element by element, and checks that the matrix
<chi_i, chi_j> = (1/6) sum_g chi_i(g) conj(chi_j(g)) is the identity, both as a sum over elements and as a sum over
classes weighted by the class sizes.
"""

import itertools
from fractions import Fraction

from mhb.figlib import FULL, figure

PERMS = [dict(zip((1, 2, 3), p)) for p in itertools.permutations((1, 2, 3))]


def fixed(g):
    return sum(1 for i in g if g[i] == i)


def sign(g):
    s = 1
    for i, j in itertools.combinations((1, 2, 3), 2):
        if g[i] > g[j]:
            s = -s
    return s


CHARS = [lambda g: 1, sign, lambda g: fixed(g) - 1]
REPS = [{1: 1, 2: 2, 3: 3}, {1: 2, 2: 1, 3: 3}, {1: 2, 2: 3, 3: 1}]
SIZES = [sum(1 for h in PERMS if fixed(h) == fixed(g)) for g in REPS]
assert SIZES == [1, 3, 2]
TABLE = [[x(g) for g in REPS] for x in CHARS]
assert TABLE == [[1, 1, 1], [1, -1, 1], [2, 0, -1]]
GRAM = [[Fraction(sum(a(g) * b(g) for g in PERMS), 6) for b in CHARS] for a in CHARS]
assert GRAM == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
assert GRAM == [[Fraction(sum(s * u * v for s, u, v in zip(SIZES, r1, r2)), 6) for r2 in TABLE] for r1 in TABLE]

ALT = ("Left: a table with columns for the classes of 1, (1 2) and (1 2 3), with sizes 1, 3, 2 above, and rows "
       "chi 1 = 1, 1, 1; chi 2 = 1, minus 1, 1; chi 3 = 2, 0, minus 1. An arrow leads to the right: the three by "
       "three matrix of inner products angle chi i, chi j, which is the identity matrix.")

HEAD = ["1", r"(1\ 2)", r"(1\ 2\ 3)"]


@figure("a8-chor-orthogonality", size=(FULL, 1.9), alt=ALT)
def orthogonality(c):
    xs = [1.2, 2.3, 3.5]
    c.text((0.2, 1.6), "class", pos="center", size="scriptsize", color="muted")
    c.label((0.2, 1.05), "|C|", pos="center", size="scriptsize", color="muted")
    for x, h, s in zip(xs, HEAD, SIZES):
        c.label((x, 1.6), h, pos="center", size="footnotesize")
        c.label((x, 1.05), str(s), pos="center", size="footnotesize", color="muted")
    c.segment((-0.3, 0.8), (4.1, 0.8), color="muted", width=0.4)
    c.segment((0.65, 1.85), (0.65, -1.1), color="muted", width=0.4)
    for i, row in enumerate(TABLE):
        y = 0.4 - 0.65 * i
        c.label((0.2, y), rf"\chi_{i + 1}", pos="center", size="footnotesize")
        for x, v in zip(xs, row):
            c.label((x, y), str(v), pos="center", size="footnotesize")
    c.arrow((4.4, 0.3), (5.4, 0.3), color="accent", width=0.8)
    c.label((4.9, 0.3), r"\langle \chi_i, \chi_j \rangle", pos="above", size="scriptsize", gap=4)
    gram = r" \\ ".join(" & ".join(str(v) for v in row) for row in GRAM)
    c.label((6.4, 0.3), r"\begin{pmatrix} " + gram + r" \end{pmatrix}", pos="center", size="footnotesize",
            box=(1.6, 1.4))
