"""D12, Chapter 4, fig:dst-tree-heights. The height of a search tree after each of 1,000 insertions.

The program inserts the keys 1, ..., 1000 in increasing order into a binary search tree with no balancing (alg:dst-bst
insertion), the same keys in a random order (seed 1) into such a tree, and the keys in increasing order into an AVL
tree (alg:dst-avl-insert). After each insertion it records the height of the tree, the number of edges on its longest
path from the root down. The method: the program checks that the sorted insertions give the height i - 1, that the AVL
tree has the height floor(log2 i) on sorted insertions, that the random tree ends with the height 19, and that the
mean final height over 100 random orders (seeds 0 to 99) lies between 20 and 23.
"""

import math
import random

from mhb.figlib import FULL, figure, style

N = 1000


def bst_heights(keys):
    root, left, right, top, out = None, {}, {}, -1, []
    for k in keys:
        d = 0
        if root is None:
            root = k
        else:
            x, d = root, 1
            while True:
                side = left if k < x else right
                if x in side:
                    x, d = side[x], d + 1
                else:
                    side[x] = k
                    break
        top = max(top, d)
        out.append(top)
    return out


def ht(t):
    return t[1] if t else -1


def mk(k, lt, rt):
    return (k, 1 + max(ht(lt), ht(rt)), lt, rt)


def rot_right(t):
    k, _, lt, rt = t
    return mk(lt[0], lt[2], mk(k, lt[3], rt))


def rot_left(t):
    k, _, lt, rt = t
    return mk(rt[0], mk(k, lt, rt[2]), rt[3])


def balance(t):
    k, _, lt, rt = t
    if ht(lt) - ht(rt) == 2:
        if ht(lt[2]) < ht(lt[3]):
            lt = rot_left(lt)
        return rot_right(mk(k, lt, rt))
    if ht(rt) - ht(lt) == 2:
        if ht(rt[3]) < ht(rt[2]):
            rt = rot_right(rt)
        return rot_left(mk(k, lt, rt))
    return t


def avl_insert(t, k):
    if t is None:
        return (k, 0, None, None)
    if k < t[0]:
        return balance(mk(t[0], avl_insert(t[2], k), t[3]))
    return balance(mk(t[0], t[2], avl_insert(t[3], k)))


def avl_heights(keys):
    t, out = None, []
    for k in keys:
        t = avl_insert(t, k)
        out.append(ht(t))
    return out


SORTED = bst_heights(range(1, N + 1))
assert SORTED == list(range(N))
AVL = avl_heights(range(1, N + 1))
assert AVL == [int(math.log2(i)) for i in range(1, N + 1)]
perm = list(range(1, N + 1))
random.Random(1).shuffle(perm)
RANDOM = bst_heights(perm)
assert RANDOM[-1] == 19
finals = []
for seed in range(100):
    p = list(range(N))
    random.Random(seed).shuffle(p)
    finals.append(bst_heights(p)[-1])
assert 20 < sum(finals) / 100 < 23

ALT = ("A plot of the height of a search tree against the number of keys inserted, from 1 to 1000, with the height "
       "on a logarithmic scale from 1 to 1000. The curve of sorted insertions into a plain search tree rises fast at "
       "first, then slowly, to 999. The line of random insertions stays low and ends at 19. The steps of an AVL tree "
       "with sorted insertions end at 9.")


def P(i, h):
    return (i / 1000 * 4.0, math.log10(max(h, 1)))


@figure("d12-dst-opening", size=(FULL * 0.85, 2.4), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 4.0, 0, 3.15, xlabel="i", ylabel="", xticks=[0, 1, 2, 3, 4],
           xticklabels=["0", "250", "500", "750", "1000"], yticks=[0, 1, 2, 3],
           yticklabels=["1", "10", "100", "1000"], grid=True, zero="")
    c.curve([P(i, SORTED[i - 1]) for i in range(2, N + 1)], color="accent")
    c.curve([P(i, RANDOM[i - 1]) for i in range(2, N + 1)], color="ink", width=style.CTRL)
    c.curve([P(i, AVL[i - 1]) for i in range(2, N + 1)], color="ink", width=style.CTRL, dash="dashed")
    c.label(P(430, 640), r"\text{sorted keys, search tree}", pos="left", size="footnotesize", color="accent")
    c.label(P(1000, 19), r"\text{random keys, search tree: } 19", pos="above left", size="footnotesize", gap=4)
    c.label(P(1000, 9), r"\text{sorted keys, AVL tree: } 9", pos="below left", size="footnotesize", gap=4)
    c.label((0, 3.45), r"\text{height}", pos="right", size="footnotesize", gap=3)
