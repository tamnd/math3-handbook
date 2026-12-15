"""D2, Chapter 4, fig:qan-dictionary. The dictionary from sets to subspaces.

Each row puts an object built from the set [n] beside its analogue built from F_q^n, with their numbers. The right
column becomes the left one at q = 1. The method: the program checks each pair of counts for n = 4, k = 2 and q = 2,
3: the q-analogue at q = 1 is the classical count, and at q a prime power it counts the subspace objects (the counts
are compared with brute force in examples/D2/qbinom).
"""

from math import comb, factorial

from mhb.figlib import FULL, figure, style


def qint(n, q):
    return sum(q ** i for i in range(n))


def qfact(n, q):
    out = 1
    for j in range(1, n + 1):
        out *= qint(j, q)
    return out


def gauss(n, k, q):
    return qfact(n, q) // (qfact(k, q) * qfact(n - k, q))


for n in range(1, 7):
    for k in range(n + 1):
        assert gauss(n, k, 1) == comb(n, k)
    assert qfact(n, 1) == factorial(n) and qint(n, 1) == n
assert gauss(4, 2, 2) == 35 and gauss(4, 2, 3) == 130 and qfact(3, 2) == 21

ROWS = [
    (r"\text{the set } [n]", r"\text{the space } \mathbb{F}_q^n"),
    (r"\text{elements: } n", r"\text{lines: } [n]_q = \tfrac{q^n - 1}{q - 1}"),
    (r"k\text{-subsets: } \binom{n}{k}", r"k\text{-subspaces: } \binom{n}{k}_q"),
    (r"\text{orderings: } n!", r"\text{maximal chains: } [n]_q!"),
    (r"\text{inclusion of subsets}", r"\text{inclusion of subspaces}"),
    (r"|A \cup B| + |A \cap B| = |A| + |B|", r"\dim (U + V) + \dim (U \cap V) = \dim U + \dim V"),
    (r"(1 + x)^n", r"\prod_{i=0}^{n-1} (1 + q^i x)"),
]

ALT = ("A table of two columns, headed sets and subspaces. The rows pair the set [n] with the space F_q^n; an "
       "element with a line, n with [n]_q; k-subsets with k-subspaces; orderings with maximal chains, n! with "
       "[n]_q!; inclusion with inclusion; the size rule for union and intersection with the dimension rule for sum "
       "and intersection; (1 + x)^n with the product of 1 + q^i x.")


@figure("d2-qan-dictionary", size=(FULL, 2.3), alt=ALT)
def dictionary(c):
    c.text((0, 0.7), "sets", pos="center", size="footnotesize", color="muted")
    c.text((6.4, 0.7), "subspaces", pos="center", size="footnotesize", color="muted")
    c.segment((-3.3, 0.35), (10.4, 0.35), color="ink", width=style.CTRL)
    c.segment((3.0, 1.0), (3.0, -len(ROWS) * 0.62 + 0.1), color="light", width=style.CTRL)
    for i, (a, b) in enumerate(ROWS):
        y = -i * 0.62
        c.label((0, y), a, pos="center", size="footnotesize", box=(5.5, 0.4))
        c.label((6.4, y), b, pos="center", size="footnotesize", box=(6.5, 0.4))
