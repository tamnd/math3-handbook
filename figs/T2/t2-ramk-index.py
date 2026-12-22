"""T2, Chapter 4, fig:ramk-index. Three primes of norm 2 and only two elements of F_2, in Dedekind's cubic field.

The three homomorphisms to F_2 are the values (a, c) with ac = 0. The program checks this, and that for each of the
eight classes b = u + va + wc modulo 2 two of the three homomorphisms take the same value. The arrows are those of b = a.
"""

from itertools import combinations, product

from mhb.figlib import WIDE, figure

HOMS = [(a, c) for a, c in product((0, 1), repeat=2) if a * c == 0]
assert HOMS == [(0, 0), (0, 1), (1, 0)]
for u, v, w in product((0, 1), repeat=3):
    values = [(u + v * a + w * c) % 2 for a, c in HOMS]
    assert any(s == t for s, t in combinations(values, 2))
IMAGE = [a for a, _ in HOMS]
assert IMAGE == [0, 0, 1]

ALT = ("Three points on the left, the primes p1, p2 and p3, and two points on the right, 0 and 1. Arrows go from p1 and "
       "p2 to 0 and from p3 to 1.")


@figure("t2-ramk-index", size=(WIDE, 1.9), alt=ALT)
def plot(c):
    left = [(0, 2.0), (0, 1.0), (0, 0.0)]
    right = [(4.6, 1.5), (4.6, 0.0)]
    for k, (p, v) in enumerate(zip(left, IMAGE)):
        q = right[v]
        d = (q[0] - p[0], q[1] - p[1])
        c.arrow((p[0] + 0.05 * d[0], p[1] + 0.05 * d[1]), (p[0] + 0.95 * d[0], p[1] + 0.95 * d[1]),
                color="accent", width=1.0)
        c.point(p, rf"\mathfrak{{p}}_{k + 1}", pos="left", color="accent", r=2.4)
    for q, t in zip(right, "01"):
        c.point(q, t, pos="right", r=2.4)
    c.label((4.6, 2.05), r"\mathbb{F}_2", pos="above", size="footnotesize")
    c.label((2.3, 2.05), r"b \bmod \mathfrak{p}_i", pos="above", size="footnotesize")
