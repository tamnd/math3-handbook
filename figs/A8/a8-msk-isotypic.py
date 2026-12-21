"""A8, Chapter 2, fig:msk-isotypic. The regular representation of S_4 split into isotypic components, 1+1+4+9+9 = 24.

The program builds five representations of S_4 from permutations: the trivial one, the sign, the plane W of degree 2
(the permutation representation on the three ways to split {0, 1, 2, 3} into two pairs, minus the trivial one), the
standard representation V_0 of degree 3 (the permutation representation on four points, minus the trivial one), and
V_0 times the sign. It checks with the averaging formula of Section 2.3 that each has dim End_G = 1 and that no two
are equivalent, that the multiplicity of each in the regular representation is its degree, and that the degrees
squared add up to 24. The traces at a transposition are 1, -1, 0, 1, -1.
"""

from fractions import Fraction
from itertools import permutations

from mhb.figlib import FULL, figure

G = list(permutations(range(4)))


def sign(p):
    return (-1) ** sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j])


def fixed(p):
    return sum(1 for i in range(4) if p[i] == i)


SPLITS = [frozenset({frozenset({0, 1}), frozenset({2, 3})}), frozenset({frozenset({0, 2}), frozenset({1, 3})}),
          frozenset({frozenset({0, 3}), frozenset({1, 2})})]


def fixed_splits(p):
    return sum(1 for s in SPLITS if frozenset(frozenset(p[i] for i in pair) for pair in s) == s)


def inv(p):
    out = [0] * 4
    for i in range(4):
        out[p[i]] = i
    return tuple(out)


CHI = {"trivial": lambda p: 1, "sign": sign, "W": lambda p: fixed_splits(p) - 1, "V_0": lambda p: fixed(p) - 1,
       "V_0 sign": lambda p: (fixed(p) - 1) * sign(p)}
DEG = {k: f(G[0]) for k, f in CHI.items()}
assert list(DEG.values()) == [1, 1, 2, 3, 3]


def pair(f, g):
    """(1/|G|) sum f(x) g(x^{-1}): the dimension of Hom_G between the representations with traces f and g."""
    return Fraction(sum(f(x) * g(inv(x)) for x in G), len(G))


for a in CHI:
    for b in CHI:
        assert pair(CHI[a], CHI[b]) == (1 if a == b else 0)
REG = lambda p: 24 if p == G[0] else 0
assert [pair(REG, f) for f in CHI.values()] == list(DEG.values())
assert sum(d * d for d in DEG.values()) == 24
T = (1, 0, 2, 3)
assert [f(T) for f in CHI.values()] == [1, -1, 0, 1, -1]

ALT = ("A 24 by 24 square grid, the matrix of the regular representation of S 4 in a basis adapted to its isotypic "
       "components. Along the diagonal are five colored blocks of sizes 1, 1, 4, 9 and 9. The block of size 4 is made of "
       "two 2 by 2 squares, and each block of size 9 is made of three 3 by 3 squares. A legend gives each component: "
       "the trivial and the sign once, W twice, V 0 three times and V 0 times the sign three times.")

COLS = ["series1", "series2", "series3", "series4", "series5"]
LEG = [r"\text{trivial: } 1 \cdot 1", r"\text{sign: } 1 \cdot 1", r"W\text{: } 2 \cdot 2",
       r"V_0\text{: } 3 \cdot 3", r"V_0 \otimes \text{sign: } 3 \cdot 3"]


@figure("a8-msk-isotypic", size=(FULL, 2.2), alt=ALT)
def isotypic(c):
    h = 0.2
    n = 24
    off = 0
    for k, d in enumerate(DEG.values()):
        for j in range(d):
            a = off + j * d
            x0, y0 = a * h, -a * h
            c.polygon([(x0, y0), (x0 + d * h, y0), (x0 + d * h, y0 - d * h), (x0, y0 - d * h)],
                      fill=f"{COLS[k]}!35", color=COLS[k], width=0.5)
        x0, y0 = off * h, -off * h
        c.polygon([(x0, y0), (x0 + d * d * h, y0), (x0 + d * d * h, y0 - d * d * h), (x0, y0 - d * d * h)],
                  color=COLS[k], width=1.0)
        off += d * d
    c.polygon([(0, 0), (n * h, 0), (n * h, -n * h), (0, -n * h)], color="muted", width=0.6)
    for k in range(5):
        y = -0.4 - 0.8 * k
        c.polygon([(6.0, y + 0.15), (6.3, y + 0.15), (6.3, y - 0.15), (6.0, y - 0.15)], fill=f"{COLS[k]}!35",
                  color=COLS[k], width=0.5)
        c.label((6.5, y), LEG[k], pos="right", size="footnotesize")
    c.label((6.0, -4.5), r"1 + 1 + 4 + 9 + 9 = 24", pos="right", size="footnotesize")
