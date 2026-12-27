"""C9, Chapter 11, fig:pqcs-hypertree. The tree of trees of SLH-DSA, drawn small: d = 3 layers of trees of height 2.

Each layer j holds 2^((d - 1 - j) h') trees, and each leaf of a tree at layer j + 1 signs the root of one tree at
layer j. The leaves of layer 0, 2^(d h') = 64 of them, sign the public keys of 64 FORS keys. The program asserts these
counts and that the marked path, leaf 1 of the top tree, leaf 2 of tree 1 at layer 1 and leaf 1 of tree 6 at layer 0,
has the tree index 6 = 1 * 4 + 2 at layer 0. The standards use d = 7 to 22 and heights 3 to 9.
"""

from mhb.figlib import figure, style, tint

D, HP = 3, 2
LEAVES = 2 ** HP
COUNT = [2 ** ((D - 1 - j) * HP) for j in range(D)]
assert COUNT == [16, 4, 1] and COUNT[0] * LEAVES == 2 ** (D * HP) == 64

PATH_LEAF = {2: 1, 1: 2, 0: 1}             # the leaf used in the marked tree of each layer
PATH_TREE = {2: 0}
for j in (1, 0):
    PATH_TREE[j] = PATH_TREE[j + 1] * LEAVES + PATH_LEAF[j + 1]
assert PATH_TREE == {2: 0, 1: 1, 0: 6}

APEX = {2: 9.4, 1: 6.9, 0: 4.4}
BASE = {2: 8.1, 1: 5.7, 0: 3.5}
WIDTH = {2: 2.6, 1: 2.2, 0: 0.8}


def centre(j, i):
    return (i + 0.5) * 16.0 / COUNT[j]


def leaf(j, i, l):
    x, w = centre(j, i), WIDTH[j]
    return (x - w / 2 + w * (l + 0.5) / LEAVES, BASE[j])


ALT = ("Three rows of triangles, each triangle a tree of four leaves. The top row has one tree, whose root at the top is "
       "the public key. The middle row has four trees and the bottom row sixteen. Thin lines join each leaf of a tree "
       "to the root of a tree in the row below. One path is drawn in the accent colour: the second leaf of the top "
       "tree signs the root of the second middle tree, whose third leaf signs the root of the seventh bottom tree. "
       "The second leaf of that tree signs the public key of a FORS key, drawn below as three small trees whose roots "
       "are hashed into one value.")


@figure("c9-pqcs-hypertree", size=(5.3, 3.0), aspect="auto", alt=ALT)
def hypertree(c):
    c.view(-2.2, 16.2, -0.2, 10.2)
    for j in (2, 1):
        for i in range(COUNT[j]):
            for l in range(LEAVES):
                child = i * LEAVES + l
                on = PATH_TREE[j] == i and PATH_LEAF[j] == l
                c.segment(leaf(j, i, l), (centre(j - 1, child), APEX[j - 1]),
                          width=style.CTRL * (2 if on else 1), color="accent" if on else tint("ink", 0.6))
    for j in range(D):
        for i in range(COUNT[j]):
            x, w = centre(j, i), WIDTH[j]
            on = PATH_TREE[j] == i
            c.polygon([(x, APEX[j]), (x - w / 2, BASE[j]), (x + w / 2, BASE[j])],
                      fill=tint("accent", 0.75) if on else None, color="accent" if on else "ink",
                      width=style.CTRL)
            if j > 0 or on:
                for l in range(LEAVES):
                    c.point(leaf(j, i, l), r=1.0 if j == 0 else 1.2,
                            color="accent" if on and PATH_LEAF[j] == l else "ink")
        c.text((-2.0, (APEX[j] + BASE[j]) / 2), f"layer {j}", pos="right", size="footnotesize")
    c.label((8, APEX[2]), "\\text{public key}", pos="above", size="footnotesize", gap=2)
    fx, fy = leaf(0, PATH_TREE[0], PATH_LEAF[0])
    c.segment((fx, fy), (fx, 2.3), width=2 * style.CTRL, color="accent")
    c.point((fx, 2.3), r=1.4, color="accent")
    for t in range(3):
        x = fx - 1.4 + 1.4 * t
        c.polygon([(x, 1.6), (x - 0.5, 0.7), (x + 0.5, 0.7)], width=style.CTRL, color="ink")
        c.segment((x, 1.6), (fx, 2.3), width=style.CTRL, color=tint("ink", 0.4))
    c.text((fx + 2.1, 1.2), "a FORS key, here of 3 trees", pos="right", size="footnotesize")
