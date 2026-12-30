"""F10, Chapter 10, fig:clto-bridge. The Schanuel topos as a bridge between two sites.

In the middle the Schanuel topos. On the left its site FinInj^op with the atomic topology, and the theory T_infty of
infinite decidable sets that it classifies. On the right the site O_G of the group G of permutations of N_{>0}, so
that the topos is B G. Under each side one count: the patterns of equality between two injective pairs, and the
orbits of G on pairs of injective pairs. The program counts the patterns by listing all equivalence relations on
{a1, a2, b1, b2} that identify no a_i with a_j and no b_i with b_j for i != j, counts the orbits of the permutations
of {1, ..., 4} on pairs of injective pairs in {1, ..., 4} (four points are enough to realize each pattern, so this is
the number of orbits of G), and checks that both are 7 = sum_k C(2, k)^2 k!.
"""

from itertools import permutations, product
from math import comb, factorial

from mhb.figlib import FULL, figure

FORMULA = sum(comb(2, k) ** 2 * factorial(k) for k in range(3))

POINTS = range(1, 5)
INJ = [(x, y) for x, y in product(POINTS, repeat=2) if x != y]
PAIRS = [(p, q) for p in INJ for q in INJ]


def pattern(p, q):
    """Which b_j equals which a_i: the set of pairs (i, j) with p[i] = q[j]."""
    return frozenset((i, j) for i in range(2) for j in range(2) if p[i] == q[j])


PATTERNS = {pattern(p, q) for p, q in PAIRS}
seen, orbits = set(), 0
for start in PAIRS:
    if start in seen:
        continue
    orbits += 1
    for s in permutations(POINTS):
        g = dict(zip(POINTS, s))
        seen.add((tuple(g[x] for x in start[0]), tuple(g[x] for x in start[1])))
assert len(seen) == len(PAIRS)
assert len(PATTERNS) == orbits == FORMULA == 7
assert all(len({i for i, _ in pt}) == len(pt) == len({j for _, j in pt}) for pt in PATTERNS)  # partial bijections

ALT = ("Three boxes in a row. The middle box is the Schanuel topos. The left box holds the site of finite sets with "
       "injections, opposite, with the atomic topology, and the theory T infinity; the right box holds the site O G "
       "of the group of permutations. Arrows labelled sheaves go from both side boxes to the middle. Under the left "
       "box: 7 patterns of two pairs of distinct points. Under the right box: 7 orbits of G on pairs of pairs.")


@figure("f10-clto-bridge", size=(FULL * 0.9, 1.7), alt=ALT)
def bridge(c):
    c.view(-3.9, 3.9, -1.0, 1.05)
    boxes = [(-2.65, 1.15), (0.0, 0.95), (2.65, 1.15)]
    for (x, hw) in boxes:
        c.rounded_rect(x - hw, -0.35, x + hw, 0.75, 0.1, color="accent" if x == 0 else "ink",
                       width=0.8 if x == 0 else 0.6)
    c.label((-2.65, 0.42), "(\\mathsf{FinInj}^{\\mathrm{op}}, J_{\\mathrm{at}})", pos="center", size="footnotesize")
    c.text((-2.65, 0.02), "theory $\\mathbb{T}_\\infty$", pos="center", size="footnotesize")
    c.text((0.0, 0.42), "Schanuel topos", pos="center", size="footnotesize", color="accent")
    c.label((0.0, 0.02), "\\mathsf{B} G", pos="center", size="footnotesize", color="accent")
    c.label((2.65, 0.42), "(\\mathcal{O}_G, J)", pos="center", size="footnotesize")
    c.text((2.65, 0.02), "$G = \\operatorname{Sym}(\\mathbb{N}_{>0})$", pos="center", size="footnotesize")
    c.arrow((-1.45, 0.2), (-1.0, 0.2), label="\\mathsf{Sh}", pos="above", at=0.5)
    c.arrow((1.45, 0.2), (1.0, 0.2), label="\\mathsf{Sh}", pos="above", at=0.5)
    c.text((-2.65, -0.65), f"{len(PATTERNS)} patterns of two injective pairs", pos="center", size="scriptsize",
           color="accent")
    c.text((2.65, -0.65), f"{orbits} orbits of $G$ on pairs of injective pairs", pos="center", size="scriptsize",
           color="accent")
    c.text((0.0, -0.9), f"$\\sum_k \\binom{{2}}{{k}}^2 k! = {FORMULA}$", pos="center", size="scriptsize")
