"""D4, Chapter 8, fig:corr-spanning-tree. Two edges of a graph and their joint law in a uniform spanning tree.

The graph is a 4-cycle a, b, c, d with the chord ac. The edges e = ab and f = cd are in the accent. Panel (a) draws
the graph, panel (b) its 8 spanning trees. The method: the program lists the 3-edge subsets with no cycle, checks
that there are 8, that e and f each lie in 5 of them and both lie in 3, so that P(e, f in T) = 3/8 = 24/64 is less
than P(e in T) P(f in T) = 25/64, and that each pair of distinct edges has P(both) <= P(one) P(other), as
prop:corr-spanning-tree says.
"""

import itertools
from fractions import Fraction

from mhb.figlib import FULL, figure, style

V = {"a": (0, 0.5), "b": (0.5, 1), "c": (1, 0.5), "d": (0.5, 0)}
EDGES = [("a", "b"), ("b", "c"), ("c", "d"), ("d", "a"), ("a", "c")]
E, F = ("a", "b"), ("c", "d")


def acyclic(es):
    root = {v: v for v in V}

    def find(x):
        while root[x] != x:
            x = root[x]
        return x

    for u, v in es:
        ru, rv = find(u), find(v)
        if ru == rv:
            return False
        root[ru] = rv
    return True


TREES = [t for t in itertools.combinations(EDGES, len(V) - 1) if acyclic(t)]
assert len(TREES) == 8


def prob(*es):
    return Fraction(sum(all(e in t for e in es) for t in TREES), len(TREES))


assert prob(E) == prob(F) == Fraction(5, 8) and prob(E, F) == Fraction(3, 8)
assert prob(E, F) == Fraction(24, 64) < prob(E) * prob(F) == Fraction(25, 64)
assert all(prob(g, h) <= prob(g) * prob(h) for g, h in itertools.combinations(EDGES, 2))

ALT = ("(a) Four dots a, b, c, d at the corners of a diamond, joined in a cycle, with a chord from a to c; the "
       "sides ab and cd are in a second color. (b) Eight small copies of the graph, each with three of its five "
       "edges: the eight spanning trees. Five of them hold ab, five hold cd, and three hold both.")


def draw(c, es, dx=0.0, dy=0.0, r=1.6, labels=False):
    for u, v in EDGES:
        on = (u, v) in es
        hot = (u, v) in (E, F)
        c.segment((V[u][0] + dx, V[u][1] + dy), (V[v][0] + dx, V[v][1] + dy),
                  color=("accent" if hot else "ink") if on else "light",
                  width=style.VECTOR if on else style.CTRL, dash="solid" if on else "dotted")
    for name, (x, y) in V.items():
        c.point((x + dx, y + dy), name if labels else None, pos={"a": "left", "b": "above", "c": "right",
                                                                  "d": "below"}[name], r=r)


@figure("d4-corr-spanning-tree", size=(FULL, 2.0), panels=2, share=False, ratios=(0.7, 2.3), alt=ALT)
def spanning(a, b):
    draw(a, EDGES, r=2.2, labels=True)
    a.label((0.25, 0.75), "e", pos="above left", color="accent", size="footnotesize")
    a.label((0.75, 0.25), "f", pos="below right", color="accent", size="footnotesize")
    a.caption = "the graph"
    for k, t in enumerate(TREES):
        draw(b, t, dx=1.5 * (k % 4), dy=-1.4 * (k // 4))
    b.caption = "its 8 spanning trees"
