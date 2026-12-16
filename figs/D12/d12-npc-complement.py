"""D12, Chapter 11, fig:npc-complement. A graph and its complement: an independent set becomes a clique.

G is the 6-cycle 0, 1, 2, 3, 4, 5 with the chord 14. The program forms the complement, checks that {0, 2, 4} is an
independent set of G and a clique of the complement, and checks by a search of all subsets that 3 is the largest size
of an independent set of G and of a clique of the complement, as prop:npc-independent-clique says.
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure, style, tint

N = 6
G = {frozenset(e) for e in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (1, 4)]}
H = {frozenset(p) for p in combinations(range(N), 2)} - G
S = (0, 2, 4)


def independent(edges, s):
    return all(frozenset(p) not in edges for p in combinations(s, 2))


def clique(edges, s):
    return all(frozenset(p) in edges for p in combinations(s, 2))


assert len(H) == 8 and independent(G, S) and clique(H, S)
best_i = max(k for k in range(N + 1) for s in combinations(range(N), k) if independent(G, s))
best_c = max(k for k in range(N + 1) for s in combinations(range(N), k) if clique(H, s))
assert best_i == best_c == 3

POS = {v: (0.7 * math.cos(math.pi / 2 - 2 * math.pi * v / N), 0.7 * math.sin(math.pi / 2 - 2 * math.pi * v / N))
       for v in range(N)}


def name(edges):
    return ", ".join(f"{min(e)}{max(e)}" for e in sorted(edges, key=sorted))


ALT = ("Left: a graph G on the vertices 0 to 5 with the edges " + name(G) + ". The vertices 0, 2, 4 form an "
       "independent set and are in the accent colour. Right: the complement of G, with the edges " + name(H) +
       ". The same three vertices form a triangle, a clique, in the accent colour.")


@figure("d12-npc-complement", size=(FULL * 0.8, 1.9), panels=2, alt=ALT)
def complement(a, b):
    for c, edges, title in ((a, G, "G"), (b, H, r"\overline{G}")):
        for e in edges:
            u, v = sorted(e)
            hot = u in S and v in S
            c.segment(POS[u], POS[v], color="accent" if hot else "muted",
                      width=style.CURVE if hot else style.CTRL)
        for v in range(N):
            hot = v in S
            c.circle(POS[v], 0.13, color="accent" if hot else "ink", width=style.CTRL,
                     fill=tint("accent", 0.75) if hot else "white")
            c.label(POS[v], str(v), pos="center", size="scriptsize")
        c.label((0, -0.9), title, pos="below", size="footnotesize")
