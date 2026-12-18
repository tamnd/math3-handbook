"""A6, Chapter 5, fig:tnsm-construction. The free group on M x N and the relations divided out, for Z/2 (x) Z/2.

The free abelian group F on the set Z/2 x Z/2 has the four basis elements [0, 0], [0, 1], [1, 0], [1, 1], drawn as a
grid of dots. The subgroup K is spanned by the additivity relations [a + a', b] - [a, b] - [a', b] and
[a, b + b'] - [a, b] - [a, b'] (over Z the third rule of a balanced map follows from these). The program builds all
of these relations, reduces them to the Smith form in pure Python, and checks that F/K is Z/2. It also checks that
[0, 0], [0, 1], [1, 0] and 2[1, 1] lie in K, so that these four span K (their span has index 2 in F as well), and
that [1, 1] does not lie in K, so 1 (x) 1 is the nonzero element of the quotient.
"""

from itertools import combinations, product
from math import gcd

from mhb.figlib import FULL, figure

E = [(0, 0), (0, 1), (1, 0), (1, 1)]
IDX = {g: i for i, g in enumerate(E)}


def vec(*terms):
    v = [0] * 4
    for k, g in terms:
        v[IDX[g]] += k
    return v


REL = []
for a, a2, b in product(range(2), repeat=3):
    REL.append(vec((1, ((a + a2) % 2, b)), (-1, (a, b)), (-1, (a2, b))))
    REL.append(vec((1, (b, (a + a2) % 2)), (-1, (b, a)), (-1, (b, a2))))


def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))


def smith(rows, n):
    """The invariant factors d_k = D_k / D_(k-1) of an integer matrix with n columns, from the gcd D_k of its
    k by k minors; it stops at the rank."""
    out, prev = [], 1
    for k in range(1, n + 1):
        g = 0
        for rs in combinations(range(len(rows)), k):
            for cs in combinations(range(n), k):
                g = gcd(g, det([[rows[i][j] for j in cs] for i in rs]))
        if g == 0:
            break
        out.append(g // prev)
        prev = g
    return out


assert smith(REL, 4) == [1, 1, 1, 2]                 # F/K = Z/2: rank 4, three units and one 2
GENS = [vec((1, (0, 0))), vec((1, (0, 1))), vec((1, (1, 0))), vec((2, (1, 1)))]
assert smith(GENS, 4) == [1, 1, 1, 2]                # the four span a subgroup of index 2 too
# each of the four is an integer combination of relations: [0, b] = -([0 + 0, b] - [0, b] - [0, b]), and so on
assert vec((-1, (0, 0))) == vec((1, (0, 0)), (-1, (0, 0)), (-1, (0, 0)))
assert vec((-1, (0, 1))) == vec((1, (0, 1)), (-1, (0, 1)), (-1, (0, 1)))
assert vec((-1, (1, 0))) == vec((1, (1, 0)), (-1, (1, 0)), (-1, (1, 0)))
two = vec((1, (0, 1)), (-1, (1, 1)), (-1, (1, 1)))  # [1 + 1, 1] - [1, 1] - [1, 1]
assert [x - y for x, y in zip(two, vec((1, (0, 1))))] == vec((-2, (1, 1)))
assert smith(REL + [vec((1, (1, 1)))], 4) == [1, 1, 1, 1]   # adding [1, 1] kills everything: [1, 1] is not in K

ALT = ("Three parts from left to right. Left: four dots in a square grid, the basis elements [a, b] of the free "
       "abelian group on Z mod 2 times Z mod 2. The three dots [0, 0], [0, 1] and [1, 0] are hollow and grey, since "
       "they lie in the subgroup K. The dot [1, 1] is in the accent colour. Middle: three relations that span K, "
       "namely [0 + 0, b] minus 2 [0, b] equals minus [0, b], the same for [a, 0], and [1 + 1, 1] minus 2 [1, 1] "
       "equals [0, 1] minus 2 [1, 1]. Right: the quotient F mod K, a group with two elements 0 and 1 tensor 1.")


@figure("a6-tnsm-construction", size=(FULL, 1.6), alt=ALT)
def construction(c):
    for (a, b) in E:
        p = (a * 1.1, b * 1.1)
        if (a, b) == (1, 1):
            c.point(p, color="accent", r=2.4)
            c.label((p[0] + 0.12, p[1]), "[1, 1]", pos="right", color="accent", size="footnotesize")
        else:
            c.point(p, color="muted", hollow=True, r=2.4)
            c.label((p[0] - 0.12, p[1]) if a == 0 else (p[0] + 0.12, p[1]), f"[{a}, {b}]",
                    pos="left" if a == 0 else "right", color="muted", size="footnotesize")
    c.label((0.55, -0.55), r"F = \mathbb{Z}^4", pos="center", size="footnotesize")
    x = 3.2
    rows = [r"[0 + 0, b] - 2[0, b] = -[0, b]",
            r"[a, 0 + 0] - 2[a, 0] = -[a, 0]",
            r"[1 + 1, 1] - 2[1, 1] = [0, 1] - 2[1, 1]"]
    for k, t in enumerate(rows):
        c.label((x, 1.25 - 0.55 * k), t, pos="right", size="footnotesize")
    c.label((x + 1.9, -0.55), r"K \ni [0, 0],\ [0, 1],\ [1, 0],\ 2[1, 1]", pos="center", size="footnotesize",
            color="muted")
    c.arrow((7.9, 0.55), (8.7, 0.55), width=0.7)
    c.label((9.0, 0.55), r"F/K = \{0,\ 1 \otimes 1\} \cong \mathbb{Z}/2", pos="right", color="accent",
            size="footnotesize")
