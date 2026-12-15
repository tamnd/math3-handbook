"""A3, Chapter 11, fig:pres-opening. The Cayley graph of the free group F_2 as a tree.

The vertices are the reduced words in a, b, a^-1, b^-1. The edge for a letter x joins w to wx. We put the empty
word at the origin, and the letter x moves right (a), up (b), left (a^-1) or down (b^-1), by a step that halves at
each level. The program lists the reduced words up to length 5, checks that there are 4 * 3^(n-1) of length n, and
checks that no two of them land on the same point, so the drawing has no crossings.
"""

from mhb.figlib import figure

DIRS = {"a": (1, 0), "b": (0, 1), "A": (-1, 0), "B": (0, -1)}
INV = {"a": "A", "A": "a", "b": "B", "B": "b"}
DEPTH = 5
STEP = 1.0

words = {"": (0.0, 0.0)}
levels = [[""]]
for n in range(1, DEPTH + 1):
    nxt = []
    for w in levels[-1]:
        for x in "abAB":
            if w and w[-1] == INV[x]:
                continue
            p = words[w]
            d = STEP / 2 ** (n - 1)
            words[w + x] = (p[0] + d * DIRS[x][0], p[1] + d * DIRS[x][1])
            nxt.append(w + x)
    levels.append(nxt)
    assert len(nxt) == 4 * 3 ** (n - 1)
pts = {(round(p[0], 6), round(p[1], 6)) for p in words.values()}
assert len(pts) == len(words)

ALT = ("A tree drawn on a square grid. From the identity e at the centre, four edges go right to a, up to b, left to "
       "a inverse and down to b inverse. From each new vertex three edges go on, each half as long as the one before, "
       "so the tree branches five times and fills a square. Edges for a are horizontal, edges for b are vertical.")


@figure("a3-pres-opening", size=(3.2, 3.2), alt=ALT)
def tree(c):
    for w, p in words.items():
        if not w:
            continue
        q = words[w[:-1]]
        n = len(w)
        col = "series1" if w[-1] in "aA" else "series2"
        c.segment(q, p, color=col, width=max(0.35, 1.1 - 0.17 * n))
    for w in levels[0] + levels[1] + levels[2]:
        c.point(words[w], r=1.7 if len(w) < 2 else 1.2)
    names = {"": "e", "a": "a", "b": "b", "A": "a^{-1}", "B": "b^{-1}"}
    poses = {"": "below right", "a": "below right", "b": "above left", "A": "above left", "B": "below right"}
    for w, t in names.items():
        c.label(words[w], t, pos=poses[w], size="footnotesize", gap=2.5)
