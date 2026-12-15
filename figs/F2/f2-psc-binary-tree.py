"""F2, Chapter 4, fig:psc-binary-tree. The binary strings of length at most 4, with 0 to the left and 1 to the right.
The strings that contain 11 are not in the tree and are drawn light. The path 0, 1, 0, 1 is marked.

The program checks that the strings without 11 form a tree (closed under initial segments), counts them by length
(the Fibonacci numbers 1, 2, 3, 5, 8), and checks that the marked path stays in the tree.
"""

import itertools

from mhb.figlib import WIDE, figure

DEPTH = 4
STRINGS = [''.join(s) for n in range(DEPTH + 1) for s in itertools.product("01", repeat=n)]
TREE = {s for s in STRINGS if "11" not in s}
assert all(s[:k] in TREE for s in TREE for k in range(len(s)))
assert [sum(1 for s in TREE if len(s) == n) for n in range(DEPTH + 1)] == [1, 2, 3, 5, 8]
PATH = ["", "0", "01", "010", "0101"]
assert all(s in TREE for s in PATH)

ALT = ("A binary tree drawn to depth 4. The root, the empty string, is at the top. Each node has a left child that "
       "adds 0 and a right child that adds 1, and is labelled with its string. Nodes whose strings contain 1 1, such "
       "as 11, 011, 110 and 1011, are light: they are not in the tree. A path in colour runs from the root through "
       "0, 01, 010 and 0101, and a dashed line below 0101 shows that it goes on.")


@figure("f2-psc-binary-tree", size=(WIDE * 1.1, 2.25), alt=ALT)
def tree(c):
    W, H = (WIDE * 1.1 - 0.12) * 2.54, (2.25 - 0.12) * 2.54
    c.view(0, W, 0, H)
    dy = 1.15

    def pos(s):
        n = len(s)
        k = int(s, 2) if s else 0
        return ((k + 0.5) / 2 ** n * W, H - 0.3 - n * dy)

    for s in STRINGS:
        if len(s) == DEPTH:
            continue
        for b in "01":
            t = s + b
            x0, y0 = pos(s)
            x1, y1 = pos(t)
            on = s in PATH and t in PATH
            col = "accent" if on else ("ink" if t in TREE else "light")
            c.segment((x0 + (x1 - x0) * 0.12, y0 - 0.22), (x1 - (x1 - x0) * 0.1, y1 + 0.22), color=col,
                      width=1.2 if on else 0.5)
    for s in STRINGS:
        x, y = pos(s)
        col = "accent" if s in PATH else ("ink" if s in TREE else "light")
        if s:
            c.label((x, y), s, pos="center", size="scriptsize" if len(s) == DEPTH else "footnotesize", color=col)
        else:
            c.point((x, y), color="accent")
    x, y = pos("0101")
    c.segment((x, y - 0.22), (x + 0.1, y - 0.5), color="accent", width=1.2, dash="dashed")
