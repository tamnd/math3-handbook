"""D9, Chapter 3, fig:dsen-tree. The decision tree of depth 2 for the selector f(x) = x_2 when x_1 = 1 and f(x) = x_3
when x_1 = -1. Checked on all 8 inputs: the tree returns f, it reads two bits on each input, and each of x_1, x_2,
x_3 changes the value of f at some input."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

from itertools import product  # noqa: E402

# A tree is (index, subtree for the answer 1, subtree for the answer -1) or a value.
TREE = (1, (2, 1, -1), (3, 1, -1))


def run(t, x, read=0):
    if isinstance(t, int):
        return t, read
    i, yes, no = t
    return run(yes if x[i - 1] == 1 else no, x, read + 1)


def sel(x):
    return x[1] if x[0] == 1 else x[2]


for x in product((1, -1), repeat=3):
    v, r = run(TREE, x)
    assert v == sel(x) and r == 2
for i in range(3):
    assert any(sel(x) != sel(tuple(-a if k == i else a for k, a in enumerate(x))) for x in product((1, -1), repeat=3))

ALT = ("A tree with a root at the top labelled x 1. Two edges go down, the left one marked 1 and the right one marked "
       "minus 1, to vertices labelled x 2 and x 3. From each of them two edges marked 1 and minus 1 go down to leaves. "
       "The leaves carry the values 1, minus 1, 1, minus 1 from left to right.")

R = 0.32


def node(c, p, text):
    c.circle(p, R, color="ink", width=style.VECTOR)
    c.label(p, text, pos="center")


def leaf(c, p, text):
    x, y = p
    c.rounded_rect(x - R, y - R * 0.85, x + R, y + R * 0.85, 0.08, color="ink", width=style.VECTOR)
    c.label(p, text, pos="center")


def edge(c, p, q, text, side):
    (x0, y0), (x1, y1) = p, q
    d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    a = (x0 + R * (x1 - x0) / d, y0 + R * (y1 - y0) / d)
    b = (x1 - R * (x1 - x0) / d, y1 - R * (y1 - y0) / d)
    c.segment(a, b, width=style.VECTOR)
    c.label(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), text, pos=side, size="footnotesize")


@figure("d9-dsen-tree", size=(3.2, 2.2), aspect="equal", alt=ALT)
def draw(c):
    root, left, right = (0.0, 2.4), (-1.6, 1.2), (1.6, 1.2)
    node(c, root, "x_1")
    node(c, left, "x_2")
    node(c, right, "x_3")
    edge(c, root, left, "1", "above left")
    edge(c, root, right, "-1", "above right")
    for parent, (i, yes, no) in ((left, TREE[1]), (right, TREE[2])):
        for dx, val, ans, side in ((-0.8, yes, "1", "left"), (0.8, no, "-1", "right")):
            p = (parent[0] + dx, 0.0)
            leaf(c, p, str(val))
            edge(c, parent, p, ans, side)
