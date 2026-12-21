"""A6, Chapter 8, fig:talg-words. The free algebra on x and y as a binary tree of words.

The root is the empty word 1. Each word w has the children wx (down left) and wy (down right), and the edges carry
the letter that is added. Level k holds the 2^k words of length k. The path 1, x, xy, xyx is in the accent colour.
The program builds the tree and checks that each word of length 3 appears once.
"""

from mhb.figlib import FULL, figure

LEVELS = [[""]]
for _ in range(3):
    LEVELS.append([w + a for w in LEVELS[-1] for a in "xy"])
assert sorted(LEVELS[3]) == LEVELS[3] and len(set(LEVELS[3])) == 8
PATH = {"", "x", "xy", "xyx"}

ALT = ("A binary tree with four levels. The root is 1. Its children are x and y, their children are xx, xy, yx "
       "and yy, and the bottom level holds the eight words xxx to yyy. Each left edge is labelled x and each right "
       "edge y. The path from 1 to x to xy to xyx is drawn in the accent colour.")

W, DY = 8.0, 0.8


def at(k, i):
    return ((i + 0.5) * W / 2 ** k, -DY * k)


@figure("a6-talg-words", size=(FULL, 2.2), alt=ALT)
def words(c):
    for k in range(3):
        for i, w in enumerate(LEVELS[k]):
            for j, a in enumerate("xy"):
                p, q = at(k, i), at(k + 1, 2 * i + j)
                hot = w in PATH and w + a in PATH
                color = "accent" if hot else "muted"
                c.segment((p[0], p[1] - 0.16), (q[0], q[1] + 0.16), color=color, width=0.9 if hot else 0.5)
                mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
                c.label(mid, a, pos="above left" if a == "x" else "above right", size="scriptsize", color=color)
    for k, level in enumerate(LEVELS):
        for i, w in enumerate(level):
            color = "accent" if w in PATH else "ink"
            c.label(at(k, i), w or "1", pos="center", size="footnotesize", color=color)
