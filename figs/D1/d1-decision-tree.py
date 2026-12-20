"""D1, Chapter 16, fig:decision-tree. The decision tree of insertion sort on three elements a, b, c.

Each inner vertex is a box with the question that insertion sort asks there; the left branch is the answer yes and the
right branch no. Each leaf is a filled box with the order of a, b, c that the algorithm outputs. The method: the program
runs insertion sort on the six orderings of three distinct numbers, records the questions and answers, builds the tree
from these paths, and checks that it has 6 different leaves, height 3, leaf depths 2, 3, 3, 2, 3, 3 from left to right
and the root question a <= b. The leaves are placed one unit apart in the order of the tree, and each inner vertex
above the middle of its two children.
"""

import math
from itertools import permutations

from mhb.figlib import FULL, figure, style, tint

NAMES = "abc"


def insertion_path(vals):
    """Insertion sort on the names a, b, c with the values vals; returns the questions with answers and the output."""
    A = list(NAMES)
    path = []
    for i in range(1, len(A)):
        x = A[i]
        j = i - 1
        while j >= 0:
            yes = vals[A[j]] <= vals[x]
            path.append((f"{A[j]} \\le {x}?", yes))
            if yes:
                break
            A[j + 1] = A[j]
            j -= 1
        A[j + 1] = x
    return path, "".join(A)


# The tree: a dict from a path prefix (a tuple of answers) to a question, or to the output at a leaf.
TREE = {}
for perm in permutations(range(3)):
    vals = dict(zip(NAMES, perm))
    path, out = insertion_path(vals)
    assert sorted(NAMES, key=vals.get) == list(out)
    for k, (q, _) in enumerate(path):
        pre = tuple(ans for _, ans in path[:k])
        assert TREE.get(pre, q) == q
        TREE[pre] = q
    TREE[tuple(ans for _, ans in path)] = out

LEAVES = sorted((p for p in TREE if len(TREE[p]) == 3), key=lambda p: [not a for a in p])
assert len(LEAVES) == 6 and len({TREE[p] for p in LEAVES}) == 6
assert [len(p) for p in LEAVES] == [2, 3, 3, 2, 3, 3] and max(len(p) for p in LEAVES) == 3
assert TREE[()] == "a \\le b?"

ALT = ("A binary tree of boxes. The root asks a <= b. Its yes branch asks b <= c; yes gives the leaf a b c, no asks "
       "a <= c, with the leaves a c b for yes and c a b for no. The no branch of the root asks a <= c; yes gives "
       "b a c, no asks b <= c, with the leaves b c a and c b a. The tree has six leaves and height 3.")

DX, DY = 0.95, 0.62
BW, BH = 0.78, 0.27     # an inner box
LW = 0.62               # a leaf box


def place(pre):
    """The x coordinate of the vertex at the prefix pre: the leaf index, or the middle of the two children."""
    if pre in LEAVES:
        return LEAVES.index(pre) * DX
    return (place(pre + (True,)) + place(pre + (False,))) / 2


def box(c, x, y, w, leaf):
    c.rounded_rect(x - w / 2, y - BH / 2, x + w / 2, y + BH / 2, 0.06, color="ink", width=style.CTRL,
                   fill=tint("accent", 0.6) if leaf else "white")


@figure("d1-decision-tree", size=(FULL * 0.85, 2.1), alt=ALT)
def decision_tree(c):
    for pre in TREE:
        if pre in LEAVES:
            continue
        x, y = place(pre), -len(pre) * DY
        for ans in (True, False):
            ch = pre + (ans,)
            cx, cy = place(ch), -len(ch) * DY
            c.segment((x, y - BH / 2), (cx, cy + BH / 2), color="muted", width=style.CTRL)
            mx, my = x + 0.6 * (cx - x), y + 0.6 * (cy - y)
            # the word goes on the outer side of the branch, square to it, so it does not touch the line
            nx, ny = (cy - y, x - cx) if ans else (y - cy, cx - x)
            c.text((mx, my), "yes" if ans else "no", pos=math.degrees(math.atan2(ny, nx)), size="footnotesize",
                   color="muted", gap=3)
    for pre, v in TREE.items():
        x, y = place(pre), -len(pre) * DY
        leaf = pre in LEAVES
        box(c, x, y, LW if leaf else BW, leaf)
        c.label((x, y), r"\,".join(v) if leaf else v, pos="center", size="footnotesize")
