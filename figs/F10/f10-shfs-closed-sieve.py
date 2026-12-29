"""F10, Chapter 3, fig:shfs-closed-sieve. A sieve of open sets on U = (0, 3) and its closure.

An open set is a finite union of open intervals, a sorted list of pairs. The sieve S on U holds the open sets inside
(0, 1.5) or inside (1, 2.5). An open V lies in the closure of S when the members of S inside V cover V, that is when
each component of V lies in the union W = (0, 2.5) of the two generators. The program checks the union W, that
(0.5, 2) lies in neither generator, that its parts (0.5, 1.5) and (1, 2) lie in the generators and cover it, and so that
(0.5, 2) is in the closure and not in S. It also checks that W itself is in the closure and not in S.
"""

from mhb.figlib import FULL, figure

from _gtop import bar, covers, union

U = (0.0, 3.0)
GENS = [(0.0, 1.5), (1.0, 2.5)]
W = union(GENS)
assert W == [(0.0, 2.5)]


def inside(i, j):
    return j[0] <= i[0] and i[1] <= j[1]


def in_S(v):
    return any(inside(v, g) for g in GENS)


def in_closure(v):
    """The members of S inside v are the parts v meet g; they cover v when v lies in W."""
    parts = [(max(v[0], g[0]), min(v[1], g[1])) for g in GENS if max(v[0], g[0]) < min(v[1], g[1])]
    return covers(parts, v)


V = (0.5, 2.0)
PARTS = [(0.5, 1.5), (1.0, 2.0)]
assert not in_S(V) and in_closure(V)
assert all(in_S(p) for p in PARTS) and covers(PARTS, V)
assert not in_S(W[0]) and in_closure(W[0])
assert not in_closure((2.0, 3.0)) and not in_closure(U)

ALT = ("Rows of open intervals over an axis from 0 to 3. The top row is U from 0 to 3. The next row has the two "
       "generators of S, from 0 to 1.5 and from 1 to 2.5. The next is W from 0 to 2.5, whose open subsets form the "
       "closure. The bottom rows show the interval from 0.5 to 2 and its two parts, from 0.5 to 1.5 and from 1 to 2, "
       "each inside a generator.")

ROWS = 3.2


@figure("f10-shfs-closed-sieve", size=(FULL, 1.9), aspect="auto", alt=ALT)
def closed_sieve(c):
    c.view(-0.9, 3.3, -0.75, ROWS + 0.35)
    bar(c, *U, ROWS, "", color="ink")
    c.label((-0.2, ROWS), "U", pos="left", size="footnotesize")
    for k, g in enumerate(GENS):
        bar(c, *g, 2.3 + 0.25 * k, "", color="series1")
    c.label((-0.2, 2.42), "S", pos="left", color="series1", size="footnotesize")
    bar(c, *W[0], 1.5, "", color="series2")
    c.label((-0.2, 1.5), "W", pos="left", color="series2", size="footnotesize")
    bar(c, *V, 0.7, "", color="series3")
    c.label((-0.2, 0.7), r"(0.5, 2)", pos="left", color="series3", size="footnotesize")
    for k, p in enumerate(PARTS):
        bar(c, *p, 0.0 + 0.25 * k, "", color="series3")
    c.text((-0.2, 0.12), "parts", pos="left", color="series3", size="footnotesize")
    c.segment((0.0, -0.4), (3.0, -0.4), color="muted")
    for x in (0, 0.5, 1, 1.5, 2, 2.5, 3):
        c.tick((x, -0.4), (0, 1))
        c.label((x, -0.4), f"{x:g}", pos="below", size="footnotesize", gap=2.6)
