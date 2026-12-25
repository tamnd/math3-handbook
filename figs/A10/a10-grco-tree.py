"""A10, Chapter 6, fig:grco-tree. The Cayley graph of the free group on a and b, to words of length 3.

Vertices are reduced words. The program checks that the graph is a tree and that the boundary of
e_a + a e_b - (a b a^-1) e_a is a b a^-1 - 1.
"""

from collections import Counter

from mhb.figlib import FULL, figure

STEP = {"a": (1, 0), "A": (-1, 0), "b": (0, 1), "B": (0, -1)}                    # A and B are the inverses


def mul(w, x):
    return w[:-1] if w and w[-1] == x.swapcase() else w + x


words, layer = [""], [""]
for _ in range(3):
    layer = [w + x for w in layer for x in "aAbB" if not w or w[-1] != x.swapcase()]
    words += layer
assert len(words) == 1 + 4 + 12 + 36
edges = [(w, mul(w, s), s) for w in words for s in "ab" if mul(w, s) in words]
assert len(edges) == len(words) - 1                                              # connected, so a tree
boundary = Counter()
for sign, w, s in ((1, "", "a"), (1, "a", "b"), (-1, "abA", "a")):
    boundary[mul(w, s)] += sign
    boundary[w] -= sign
assert {w: v for w, v in boundary.items() if v} == {"abA": 1, "": -1}

ALT = ("A tree. From the middle vertex 1 four edges lead right, left, up and down. From each end three shorter edges "
       "lead on, and from their ends three edges that are shorter again. The path from 1 right to a, up to a b, and "
       "left to a b a inverse is colored. On the right its three terms are listed: e a, a e b, and minus a b a inverse "
       "e a.")


def at(w):
    x = y = 0.0
    for i, s in enumerate(w):
        dx, dy = STEP[s]
        x, y = x + dx * 2.15 / 2 ** i, y + dy * 2.15 / 2 ** i
    return x, y


@figure("a10-grco-tree", size=(FULL, 3.1), alt=ALT)
def tree(c):
    path = ["", "a", "ab", "abA"]
    for u, v, _ in edges:
        c.segment(at(u), at(v), color="muted", width=0.6)
    for w in words:
        if w not in path:
            c.point(at(w), r=1.3 if len(w) == 3 else 1.6, color="ink")
    for u, v in zip(path, path[1:]):
        c.segment(at(u), at(v), color="accent", width=1.6)
    for w, name, pos in (("", "1", "below left"), ("a", "a", "below right"), ("ab", "ab", "above right"),
                         ("abA", "aba^{-1}", "above left")):
        c.point(at(w), name, pos=pos, r=2.2, color="accent", lcolor="ink", size="footnotesize", halo=True)
    x = 5.0
    c.label((x, 1.1), "aba^{-1} - 1", pos="right")
    for y, t in ((0.4, "= d(e_a)"), (-0.2, r"\phantom{=}\; + d(a\, e_b)"), (-0.8, r"\phantom{=}\; - d(aba^{-1} e_a)")):
        c.label((x, y), t, pos="right", color="accent")
