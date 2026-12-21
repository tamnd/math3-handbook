"""D4, Chapter 6, fig:drch-subdivision-embed. Embedding the 1-subdivision of K_4 through common neighbors.

G has a set U = {u_1, ..., u_4} on the top row and 12 vertices w_1, ..., w_12 on the bottom row. The vertex u_i is
adjacent to every w except w_i, so each pair of U has 10 common neighbors, and 10 = k + C(k, 2) for k = 4. The method:
the program takes the six pairs of U in lexicographic order and gives each pair the first unused common neighbor, as
in the embedding lemma. It checks that the six chosen vertices are distinct, that each is adjacent to both vertices
of its pair, and that the choice is w_3, w_2, w_5, w_1, w_6, w_7.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style

K, W = 4, 12
NU = [set(range(W)) - {i} for i in range(K)]
PAIRS = list(combinations(range(K), 2))
assert all(len(NU[i] & NU[j]) == K + len(PAIRS) for i, j in PAIRS)
used, MIDDLE = set(), []
for i, j in PAIRS:
    w = min(x for x in NU[i] & NU[j] if x not in used)
    used.add(w)
    MIDDLE.append(w)
assert len(set(MIDDLE)) == len(PAIRS) and all(MIDDLE[e] in NU[i] & NU[j] for e, (i, j) in enumerate(PAIRS))
assert MIDDLE == [2, 1, 4, 0, 5, 6]


def upos(i):
    return (1.0 + 3.0 * i, 1.4)


def wpos(w):
    return (w * 1.0, 0.0)


ALT = ("A graph with four colored dots on top and twelve dots below. Each top dot is joined by thin gray edges to "
       "eleven bottom dots. Six bottom dots are colored, and each is joined by two thick edges to a different pair "
       "of top dots, so the thick edges form a copy of K_4 with one extra dot on each edge.")


@figure("d4-drch-subdivision-embed", size=(FULL, 2.0), alt=ALT)
def subembed(c):
    for i in range(K):
        for w in NU[i]:
            c.segment(upos(i), wpos(w), color="light", width=style.CTRL)
    for e, (i, j) in enumerate(PAIRS):
        c.segment(upos(i), wpos(MIDDLE[e]), color="accent", width=style.CURVE)
        c.segment(upos(j), wpos(MIDDLE[e]), color="accent", width=style.CURVE)
    for i in range(K):
        c.point(upos(i), color="accent", r=2.6)
        c.label(upos(i), "u_%d" % (i + 1), pos="above")
    for w in range(W):
        on = w in MIDDLE
        c.point(wpos(w), color="accent" if on else "muted", r=2.4 if on else 1.8)
