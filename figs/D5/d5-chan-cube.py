"""D5, Chapter 1, fig:chan-cube. The cube Q_3 and the balls of radius 1 around the words of the repetition code.

The vertices are the 8 binary words of length 3, drawn in an oblique projection: bit 1 goes right, bit 2 goes up and
bit 3 goes back. Two words are joined when their Hamming distance is 1. The program computes the balls B(000, 1)
and B(111, 1) from the distance, checks that they are disjoint and hold all 8 words, and checks that the graph
distance (by breadth first search) equals the Hamming distance for every pair, as ex:chan-cube states.
"""

from itertools import product

from mhb.figlib import figure

WORDS = ["".join(w) for w in product("01", repeat=3)]


def dist(x, y):
    return sum(a != b for a, b in zip(x, y))


EDGES = [(x, y) for x in WORDS for y in WORDS if x < y and dist(x, y) == 1]
BALL0 = {w for w in WORDS if dist(w, "000") <= 1}
BALL1 = {w for w in WORDS if dist(w, "111") <= 1}
assert len(EDGES) == 12 and BALL0 == {"000", "100", "010", "001"}
assert not BALL0 & BALL1 and BALL0 | BALL1 == set(WORDS)


def bfs(s):
    seen, layer, k = {s: 0}, [s], 0
    while layer:
        k += 1
        nxt = [v for u in layer for (a, b) in EDGES for v in ((b,) if a == u else (a,) if b == u else ()) if v not in seen]
        for v in nxt:
            seen.setdefault(v, k)
        layer = list(dict.fromkeys(nxt))
    return seen


assert all(bfs(x)[y] == dist(x, y) for x in WORDS for y in WORDS)


def pos(w):
    a, b, c = (int(t) for t in w)
    return (2.0 * a + 0.9 * c, 2.0 * b + 0.75 * c)


ALT = ("A cube drawn in perspective with the eight binary words of length 3 at its corners and its twelve edges. The "
       "word 000 is at the front lower left and 111 at the back upper right. The corner 000 and its three neighbours "
       "100, 010 and 001 are dark dots, with their three edges drawn thick; the corner 111 and its neighbours 011, "
       "101 and 110 are light dots, with their edges drawn thick too.")

LABEL_POS = {"000": "below left", "100": "below right", "010": "above left", "110": "above left", "001": "below right",
             "101": "below right", "011": "above left", "111": "above right"}


@figure("d5-chan-cube", size=(3.2, 2.5), alt=ALT)
def cube(c):
    for x, y in EDGES:
        inner = (x in BALL0 and y in BALL0) or (x in BALL1 and y in BALL1)
        c.segment(pos(x), pos(y), color="accent" if inner and x in BALL0 else "ink" if inner else "muted",
                  width=1.4 if inner else 0.6, dash="solid" if inner else "dashed")
    for w in WORDS:
        dark = w in BALL0
        c.point(pos(w), w, pos=LABEL_POS[w], color="accent" if dark else "ink", hollow=not dark, r=2.6,
                lcolor="ink", size="footnotesize")
