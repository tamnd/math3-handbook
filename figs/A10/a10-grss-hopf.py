"""A10, Chapter 10, fig:grss-hopf. The subgroups of a free group in Hopf's formula.

The program checks the quotients for G = C_2 x C_2 in an image of F/[F, R], the group of the upper triangular matrices over F_2
that x and y generate.
"""

from itertools import product

from mhb.figlib import WIDE, figure


def mul(a, b):  # (r, s, t) is the matrix with the entries r, s above the diagonal and t in the corner
    return (a[0] + b[0]) % 2, (a[1] + b[1]) % 2, (a[2] + b[2] + a[0] * b[1]) % 2


def span(gens):
    s = {(0, 0, 0)}
    while True:
        t = s | {mul(a, g) for a in s for g in gens}
        if t == s:
            return s
        s = t


E = set(product(range(2), repeat=3))
X, Y = (1, 0, 0), (0, 1, 0)
INV = {a: b for a in E for b in E if mul(a, b) == (0, 0, 0)}


def comm(a, b):
    return mul(mul(a, b), mul(INV[a], INV[b]))


DE = span({comm(a, b) for a in E for b in E})
R = span({mul(X, X), mul(Y, Y), comm(X, Y)})
assert span({X, Y}) == E and span({comm(a, r) for a in E for r in R}) == {(0, 0, 0)}
assert len(R & DE) == 2 and len(E) // len(span(R | DE)) == 4  # H_2 = Z/2 and H_1 = C_2 x C_2

ALT = ("A diagram of subgroups. F is at the top. Below it is R times the commutator group of F, and the line between them has "
       "the name H 1 of G. Two lines go down from there, to R on the left and to the commutator group of F on the right. "
       "From both a line goes down to their intersection. A colored line goes from the intersection down to the subgroup "
       "of the commutators of F and R, with the name H 2 of G.")
AT = {"F": (0, 5.0), "J": (0, 3.8), "R": (-1.3, 2.6), "D": (1.3, 2.6), "I": (0, 1.4), "C": (0, 0.2)}
NAME = {"F": "F", "J": "R[F, F]", "R": "R", "D": "[F, F]", "I": "R \\cap [F, F]", "C": "[F, R]"}


@figure("a10-grss-hopf", size=(WIDE, 2.9), alt=ALT)
def hopf(c):
    for a, b in (("F", "J"), ("J", "R"), ("J", "D"), ("R", "I"), ("D", "I"), ("I", "C")):
        c.segment(AT[a], AT[b], color="accent" if b == "C" else "ink", width=1.8 if b == "C" else 0.8)
    for v, p in AT.items():
        c.point(p, NAME[v], pos="left" if v == "R" else "right", r=2.2)
    c.label((-0.15, 4.4), r"H_1(G, \mathbb{Z})", pos="left", size="small")
    c.label((-0.15, 0.8), r"H_2(G, \mathbb{Z})", pos="left", size="small", color="accent")
