"""D12, Chapter 2, fig:srt-decision-average. The decision tree of insertion sort on three keys, with the leaf depths.

Each inner node asks the question of insertion sort (D1, alg:insertion-sort) on the keys a, b, c; the left branch is
the answer yes. Each leaf is the order that the algorithm outputs, with its depth under it. The six leaves have the
depths 2, 3, 3, 2, 3, 3, so the mean number of comparisons on a random order is 16/6, about 2.67, while log2 6 is about
2.58. The method: the program runs insertion sort on the six orders of three distinct numbers, builds the tree from the
questions and answers, and checks the six leaves, their depths and the two numbers.
"""

import math
from fractions import Fraction
from itertools import permutations

from mhb.figlib import FULL, figure, style, tint

NAMES = "abc"


def insertion_path(vals):
    A, path = list(NAMES), []
    for i in range(1, len(A)):
        x, j = A[i], i - 1
        while j >= 0:
            yes = vals[A[j]] <= vals[x]
            path.append((f"{A[j]} \\le {x}?", yes))
            if yes:
                break
            A[j + 1] = A[j]
            j -= 1
        A[j + 1] = x
    return path, "".join(A)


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
DEPTHS = [len(p) for p in LEAVES]
assert len({TREE[p] for p in LEAVES}) == 6 and DEPTHS == [2, 3, 3, 2, 3, 3]
MEAN = Fraction(sum(DEPTHS), 6)
assert MEAN == Fraction(8, 3) and MEAN > math.log2(6) and round(math.log2(6), 2) == 2.58

ALT = ("A binary tree of boxes. The root asks a <= b. Its yes branch asks b <= c; yes gives the leaf a b c at depth 2, "
       "no asks a <= c, with the leaves a c b and c a b at depth 3. The no branch of the root asks a <= c; yes gives "
       "b a c at depth 2, no asks b <= c, with the leaves b c a and c b a at depth 3. A line under the leaves reads: "
       "mean depth 16/6, about 2.67, at least log2 6, about 2.58.")

DX, DY = 0.95, 0.62
BW, BH, LW = 0.78, 0.27, 0.62


def place(pre):
    if pre in LEAVES:
        return LEAVES.index(pre) * DX
    return (place(pre + (True,)) + place(pre + (False,))) / 2


@figure("d12-srt-decision-average", size=(FULL * 0.85, 2.3), alt=ALT)
def decision(c):
    for pre in TREE:
        if pre in LEAVES:
            continue
        x, y = place(pre), -len(pre) * DY
        for ans in (True, False):
            ch = pre + (ans,)
            cx, cy = place(ch), -len(ch) * DY
            c.segment((x, y - BH / 2), (cx, cy + BH / 2), color="muted", width=style.CTRL)
    for pre, v in TREE.items():
        x, y = place(pre), -len(pre) * DY
        leaf = pre in LEAVES
        w = LW if leaf else BW
        c.rounded_rect(x - w / 2, y - BH / 2, x + w / 2, y + BH / 2, 0.06, color="ink", width=style.CTRL,
                       fill=tint("accent", 0.6) if leaf else "white")
        c.label((x, y), r"\,".join(v) if leaf else v, pos="center", size="footnotesize")
        if leaf:
            c.label((x, y - BH / 2), str(len(pre)), pos="below", size="footnotesize", color="accent", gap=2)
    y = -3 * DY - 0.75
    c.label((2.5 * DX, y), r"\text{mean depth } \tfrac{16}{6} \approx 2.67 \;\ge\; \log_2 6 \approx 2.58",
            pos="center", size="footnotesize")
