"""G17, Chapter 3, fig:grow-tree.

The generators of the group of Grigorchuk on the tree of the words in 0 and 1. (a) The generator a changes the first
letter, so it exchanges the two halves of the tree. (b) The generators b, c and d. The letter at the vertex 1^k 0 says
whether the map exchanges the two halves below this vertex. The program computes these letters from b = (a, c), c =
(a, d) and d = (1, b), and it checks that b, c and d have the order 2 and that bcd = 1 on the words of 8 letters.
"""

import itertools

from mhb.figlib import FULL, figure, tint

PARTS = {"b": "ac", "c": "ad", "d": "1b"}


def act(s, w):
    if s == "1" or not w:
        return w
    if s == "a":
        return "10"[int(w[0])] + w[1:]
    return w[0] + act(PARTS[s][int(w[0])], w[1:])


DEPTH = 4
PATTERN = {}
for s0 in "bcd":
    s, row = s0, ""
    for _ in range(DEPTH):
        row, s = row + PARTS[s][0], PARTS[s][1]
    PATTERN[s0] = row
assert PATTERN == {"b": "aa1a", "c": "a1aa", "d": "1aa1"}
WORDS = ["".join(w) for w in itertools.product("01", repeat=8)]
assert all(act(s, act(s, w)) == w for s in "abcd" for w in WORDS)
assert all(act("b", act("c", act("d", w))) == w for w in WORDS)
ALT = ("On the left a binary tree with the vertices 0 and 1 at the first level, and an arrow with two tips between the "
       "two halves. On the right three copies of the right branch of a tree, for b, c and d. At each vertex a small "
       "triangle hangs on the left. The triangles have the letters a, a, 1, a for b, the letters a, 1, a, a for c, "
       "and 1, a, a, 1 for d.")


@figure("g17-grow-tree", size=(FULL, 2.6), panels=2, share=False, ratios=(1, 1.75), alt=ALT)
def tree(a, b):
    place = {"": (0.0, 0.0)}
    for k in range(1, 5):
        for w in itertools.product("01", repeat=k):
            w = "".join(w)
            x, y = place[w[:-1]]
            place[w] = (x + (1 if w[-1] == "1" else -1) * 1.6 / 2 ** (k - 1), -0.95 * k)
            a.path([(x, y), place[w]], color="ink", width=0.9 if k < 4 else 0.6)
    for w, p in place.items():
        a.point(p, r=1.8 if len(w) < 4 else 1.2)
    a.label(place["0"], "0", pos="left")
    a.label(place["1"], "1", pos="right")
    a.arrow((-1.05, -1.0), (1.05, -1.0), color="accent", width=1.3, both=True)
    a.label((0, -1.0), "a", pos="below", color="accent", gap=3)
    a.view(-3.2, 3.2, -4.0, 0.25)
    for i, (s, row) in enumerate(PATTERN.items()):
        ox = 3.5 * i
        b.label((ox, 0), s, pos="above", color="accent", gap=4)
        for k, letter in enumerate(row):
            x, y = ox + 0.45 * k, -0.95 * k
            b.path([(x, y), (x + 0.45, y - 0.95)], width=0.9)
            b.path([(x, y), (x - 0.75, y - 0.55)], width=0.9)
            on = letter == "a"
            tx, ty = x - 0.75, y - 0.55
            b.path([(tx, ty), (tx - 0.36, ty - 0.62), (tx + 0.36, ty - 0.62)], closed=True, width=0.7,
                   color="accent" if on else "muted", fill=tint("accent", 0.75) if on else None)
            b.point((x, y), r=1.6)
            b.label((tx - 0.22, ty - 0.36), letter, pos="left", size="footnotesize", gap=3,
                    color="accent" if on else "muted")
        x, y = ox + 0.45 * DEPTH, -0.95 * DEPTH
        b.path([(x, y), (x + 0.2, y - 0.42)], width=0.9, dash="dotted")
        b.label((ox + 0.45, -0.95), "1", pos="right", size="footnotesize", gap=2.5)
        b.label((ox + 0.9, -1.9), "11", pos="right", size="footnotesize", gap=2.5)
        b.label((ox + 1.35, -2.85), "111", pos="right", size="footnotesize", gap=2.5)
