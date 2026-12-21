"""A8, Chapter 11, fig:modr-opening. The submodules of the permutation module k^3 of S_3 over F_2 and over F_3.

The program lists every subspace of F_p^3 for p = 2 and 3, keeps those stable under the transposition (1 2) and the
3-cycle (1 2 3), and checks that there are four of them in each case. Over F_2 the line L and the plane V_0 meet in 0
and span k^3, a diamond. Over F_3 they form the chain 0 < L < V_0 < k^3.
"""

import itertools

from mhb.figlib import FULL, figure, tint


def subspaces(p):
    vecs = list(itertools.product(range(p), repeat=3))
    seen = set()
    for gens in itertools.chain.from_iterable(itertools.combinations(vecs, r) for r in range(4)):
        span = {tuple(sum(c * g[i] for c, g in zip(cs, gens)) % p for i in range(3))
                for cs in itertools.product(range(p), repeat=len(gens))} if gens else {(0, 0, 0)}
        seen.add(frozenset(span))
    return seen


def stable(U, p):
    perms = [(1, 0, 2), (1, 2, 0)]
    return all(tuple(v[q] for q in perm) in U for v in U for perm in perms)


SUB = {p: sorted((U for U in subspaces(p) if stable(U, p)), key=len) for p in (2, 3)}
assert [len(U) for U in SUB[2]] == [1, 2, 4, 8]
assert [len(U) for U in SUB[3]] == [1, 3, 9, 27]
L2, V2 = SUB[2][1], SUB[2][2]
assert (1, 1, 1) in L2 and (1, 1, 1) not in V2 and L2 & V2 == {(0, 0, 0)}
L3, V3 = SUB[3][1], SUB[3][2]
assert (1, 1, 1) in L3 and L3 <= V3

ALT = ("Two diagrams of submodules. Left, over F_2: a diamond with 0 at the bottom, L and V_0 in the middle, and k "
       "cubed at the top. Right, over F_3: a vertical chain 0, L, V_0, k cubed, with the factors 1, sgn and 1 "
       "written beside the three steps.")


def node(c, p, words, col):
    x, y = p
    c.rounded_rect(x - 0.55, y - 0.28, x + 0.55, y + 0.28, 0.12, color=col, width=0.6, fill=tint(col, 0.88))
    c.label(p, words, pos="center", size="footnotesize")


@figure("a8-modr-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    c.view(-0.5, 12.9, -0.6, 5.2)
    # F_2: the diamond
    pts = {"0": (3.0, 0.0), "L": (1.4, 2.1), "V": (4.6, 2.1), "k": (3.0, 4.2)}
    for a, b in [("0", "L"), ("0", "V"), ("L", "k"), ("V", "k")]:
        c.segment(pts[a], pts[b], color="muted", width=0.6)
    for key, words in [("0", "0"), ("L", "L"), ("V", "V_0"), ("k", "k^3")]:
        node(c, pts[key], words, "series1")
    c.text((3.0, 5.0), r"over $\mathbb{F}_2$", size="footnotesize")
    # F_3: the chain
    ys = [0.0, 1.4, 2.8, 4.2]
    for y0, y1, f in zip(ys, ys[1:], ["1", r"\operatorname{sgn}", "1"]):
        c.segment((9.5, y0), (9.5, y1), color="muted", width=0.6)
        c.label((9.8, (y0 + y1) / 2), f, pos="right", size="footnotesize", color="series2")
    for y, words in zip(ys, ["0", "L", "V_0", "k^3"]):
        node(c, (9.5, y), words, "series2")
    c.text((9.5, 5.0), r"over $\mathbb{F}_3$", size="footnotesize")
