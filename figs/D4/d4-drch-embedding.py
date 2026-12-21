"""D4, Chapter 6, fig:drch-embedding. The greedy embedding of a bipartite graph into a rich set.

H is the cycle C_6 with parts A = {a_1, a_2, a_3} and B = {b_1, b_2, b_3}, where b_j is adjacent to a_j and
a_(j+1), indices mod 3. G has a set U = {u_1, u_2, u_3} (top row) and 8 more vertices w_1, ..., w_8 (bottom row).
Each u_i has 7 neighbors among the w's, and each pair of U has exactly 6 = a + b common neighbors. The method: the
program sends a_i to u_i, and each b_j in turn to the first unused common neighbor of the images of its two
neighbors. It checks that the map is injective and sends edges to edges, and that it uses w_1, w_2 and w_3.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style

A, B, W = 3, 3, 8
HB = [(j, (j + 1) % A) for j in range(B)]
NU = [set(range(W)) - {7}, set(range(W)) - {6}, set(range(W)) - {0}]
assert all(len(NU[i] & NU[j]) == A + B for i, j in combinations(range(A), 2))

used, IMAGE = set(), []
for i, j in HB:
    w = min(x for x in NU[i] & NU[j] if x not in used)
    used.add(w)
    IMAGE.append(w)
assert IMAGE == [0, 1, 2]
assert len(set(IMAGE)) == B and all(IMAGE[k] in NU[i] and IMAGE[k] in NU[j] for k, (i, j) in enumerate(HB))


def hpos(side, k):
    return ((k * 2.0 + 0.5) if side == "A" else (k * 2.0 + 1.5), 1.0 if side == "A" else 0.0)


def gpos(side, k):
    return ((k * 2.0 + 1.5) if side == "U" else k * 1.0, 1.0 if side == "U" else 0.0)


ALT = ("Two drawings. (a) A six-cycle drawn as a bipartite graph, with three dots a_1, a_2, a_3 on top and three dots "
       "b_1, b_2, b_3 below. (b) A graph with three colored dots on top and eight dots below. Each top dot is joined "
       "to seven bottom dots by thin edges. The first three bottom dots are colored, and thick edges join each of "
       "them to two top dots, forming a six-cycle.")


@figure("d4-drch-embedding", size=(FULL, 2.1), panels=2, alt=ALT)
def embedding(a, b):
    for k, (i, j) in enumerate(HB):
        a.segment(hpos("A", i), hpos("B", k), color="ink", width=style.CURVE)
        a.segment(hpos("A", j), hpos("B", k), color="ink", width=style.CURVE)
    for i in range(A):
        a.point(hpos("A", i), color="accent", r=2.6)
        a.label(hpos("A", i), "a_%d" % (i + 1), pos="above")
    for k in range(B):
        a.point(hpos("B", k), color="ink", r=2.6)
        a.label(hpos("B", k), "b_%d" % (k + 1), pos="below")
    a.caption = r"$H = C_6$"
    for i in range(A):
        for w in NU[i]:
            b.segment(gpos("U", i), gpos("W", w), color="light", width=style.CTRL)
    for k, (i, j) in enumerate(HB):
        b.segment(gpos("U", i), gpos("W", IMAGE[k]), color="accent", width=style.CURVE)
        b.segment(gpos("U", j), gpos("W", IMAGE[k]), color="accent", width=style.CURVE)
    for i in range(A):
        b.point(gpos("U", i), color="accent", r=2.6)
        b.label(gpos("U", i), "u_%d" % (i + 1), pos="above")
    for w in range(W):
        on = w in IMAGE
        b.point(gpos("W", w), color="accent" if on else "muted", r=2.6 if on else 1.8)
    b.caption = r"$U$ and the images of $b_1, b_2, b_3$"
