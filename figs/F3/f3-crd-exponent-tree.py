"""F3, Chapter 6, fig:crd-exponent-tree. The functions from 3 to 2 as the leaves of a binary tree.

A function f from 3 = {0, 1, 2} to 2 = {0, 1} is three choices, f(0), f(1) and f(2), each of 2 values. The tree makes
the choices in turn, so its leaves are the 2^3 = 8 functions. The program builds the tree and checks that the leaves
are the 8 strings of length 3.
"""

from itertools import product

from mhb.figlib import FULL, figure

LEAVES = ["".join(p) for p in product("01", repeat=3)]
assert len(LEAVES) == 2 ** 3 == len(set(LEAVES))


def pos(word):
    d = len(word)
    if d == 0:
        return (3.5, 3.0)
    k = int(word, 2)
    w = 8 / 2 ** d
    return (k * w + w / 2 - 0.5, 3.0 - d)


ALT = ("A binary tree of depth 3. The root branches by the value f(0), the next level by f(1) and the last by f(2), with "
       "edges labelled 0 and 1. The 8 leaves carry the strings 000, 001, 010, 011, 100, 101, 110 and 111, the functions "
       "from 3 to 2 written as their lists of values.")


@figure("f3-crd-exponent-tree", size=(FULL * 0.7, 1.9), alt=ALT)
def exponent_tree(c):
    for d in range(3):
        for k in range(2 ** d):
            w = format(k, f"0{d}b") if d else ""
            for b in "01":
                c.segment(pos(w), pos(w + b), width=0.5)
                mid = ((pos(w)[0] + pos(w + b)[0]) / 2, (pos(w)[1] + pos(w + b)[1]) / 2)
                if d < 2:
                    c.label(mid, b, pos="above left" if b == "0" else "above right", size="scriptsize", color="muted")
        c.label((-0.9, 3.0 - d - 0.5), f"f({d})", pos="left", size="footnotesize")
    for w in [""] + [format(k, f"0{d}b") for d in (1, 2) for k in range(2 ** d)]:
        c.point(pos(w), r=1.4)
    for leaf in LEAVES:
        c.point(pos(leaf), r=1.6, color="accent")
        c.label(pos(leaf), leaf, pos="below", size="footnotesize")
