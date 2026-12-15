"""D11, Chapter 9, fig:ogr-cards. The card trick with hands of two cards as a bipartite graph.

A hand of two cards is joined to each card that the assistant may show from it. Left: a deck of 3 cards. Each hand has
2 edges and each card has 2 edges, so the graph is 2-regular, and the coloured perfect matching is a strategy: from the
card c, the magician names the next card in the cycle 1 -> 2 -> 3 -> 1. Right: a deck of 4 cards. The 6 hands have
only 4 cards to show, so no matching covers the hands. The method: the program builds both graphs, checks the
degrees, checks that the coloured edges form a perfect matching, and checks by a search that no matching of the
right graph covers the hands.
"""

import itertools

from mhb.figlib import FULL, figure, tint


def graph(n):
    hands = list(itertools.combinations(range(1, n + 1), 2))
    return hands, [(h, c) for h in hands for c in h]


H3, E3 = graph(3)
assert all(sum(1 for h, c in E3 if h == x) == 2 for x in H3)
assert all(sum(1 for h, c in E3 if c == x) == 2 for x in range(1, 4))
MATCH = {(1, 2): 1, (2, 3): 2, (1, 3): 3}  # show c; the hidden card is c + 1 (mod 3)
assert sorted(MATCH.values()) == [1, 2, 3] and all(c in h for h, c in MATCH.items())
assert all(({*h} - {c}).pop() == c % 3 + 1 for h, c in MATCH.items())
H4, E4 = graph(4)
assert len(H4) == 6
assert not any(len(set(f)) == 6 and all(c in h for h, c in zip(H4, f)) for f in itertools.product(range(1, 5), repeat=6))

ALT = ("Two bipartite graphs. Left: three hands, 12, 13 and 23, in a top row and three cards, 1, 2 and 3, in a bottom "
       "row; each hand is joined to its two cards, and three coloured edges join 12 to 1, 23 to 2 and 13 to 3. "
       "Right: six hands of a deck of four cards in a top row and the four cards in a bottom row, each hand joined to "
       "its two cards, with no edge coloured.")


def draw(c, hands, edges, width, match=None):
    nh, ncards = len(hands), max(max(h) for h in hands)
    hx = {h: (i - (nh - 1) / 2) * width / max(nh - 1, 1) for i, h in enumerate(hands)}
    cx = {k: (k - 1 - (ncards - 1) / 2) * width / max(nh - 1, 1) * 1.2 for k in range(1, ncards + 1)}
    for h, k in edges:
        hot = match is not None and match.get(h) == k
        c.segment((hx[h], 1.0), (cx[k], 0.0), color="accent" if hot else tint("ink", 0.5), width=1.6 if hot else 0.7)
    for h in hands:
        c.point((hx[h], 1.0), r=2.2)
        c.label((hx[h], 1.22), r"\{" + ",".join(map(str, h)) + r"\}", pos="center", size="footnotesize")
    for k in range(1, ncards + 1):
        c.point((cx[k], 0.0), r=2.2)
        c.label((cx[k], -0.22), str(k), pos="center", size="footnotesize")


@figure("d11-ogr-cards", size=(FULL, 1.6), panels=2, alt=ALT)
def cards(left, right):
    draw(left, H3, E3, 2.0, MATCH)
    draw(right, H4, E4, 3.2)
