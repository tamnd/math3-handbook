"""A3, Chapter 3, fig:hom-diamond. The diamond of the second isomorphism theorem.

For a subgroup H and a normal subgroup N, the subgroups HN, H, N and H cap N form a diamond, and the two thick sides
give isomorphic quotients HN/N and H/(H cap N). The right panel is the case of S_4 with H the permutations that fix 4
and N = V, the identity with the three products of two disjoint transpositions. The program checks the orders 24, 6,
4 and 1 there.
"""

from itertools import permutations

from mhb.figlib import FULL, figure

G = list(permutations(range(4)))


def mul(p, q):
    return tuple(p[q[i]] for i in range(4))


H = [g for g in G if g[3] == 3]
V = [(0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)]
assert all(mul(mul(g, v), tuple(g.index(i) for i in range(4))) in V for g in G for v in V)   # V is normal
HN = {mul(h, v) for h in H for v in V}
assert len(H) == 6 and len(HN) == 24 and set(H) & set(V) == {(0, 1, 2, 3)}

ALT = ("Two diamonds. Left: H N at the top, H on the left and N on the right in the middle, and H intersect N at the "
       "bottom. The side from N up to H N and the side from H intersect N up to H are thick and blue, labelled H N "
       "mod N and H mod H intersect N. Right: the same diamond with S4 (order 24) at the top, S3 (order 6) on the "
       "left, V (order 4) on the right and the trivial group at the bottom.")


def diamond(c, top, left, right, bottom, sides):
    T, L, R, B = (0, 1.5), (-1, 0.75), (1, 0.75), (0, 0)
    c.segment(L, T, color="muted", width=0.7)
    c.segment(B, R, color="muted", width=0.7)
    c.segment(R, T, color="series1", width=1.8)
    c.segment(B, L, color="series1", width=1.8)
    for p, s in ((T, top), (L, left), (R, right), (B, bottom)):
        c.point(p, color="ink", r=2.2)
    c.label(T, top, pos="above", size="footnotesize", gap=4)
    c.label(L, left, pos="left", size="footnotesize", gap=5)
    c.label(R, right, pos="right", size="footnotesize", gap=5)
    c.label(B, bottom, pos="below", size="footnotesize", gap=4)
    if sides:
        c.label((0.5, 1.12), sides[0], pos="above right", size="scriptsize", color="series1")
        c.label((-0.5, 0.38), sides[1], pos="below left", size="scriptsize", color="series1")


@figure("a3-hom-diamond", size=(FULL, 2.2), panels=2, alt=ALT)
def dia(a, b):
    diamond(a, "HN", "H", "N", r"H \cap N", (r"HN/N", r"H/(H \cap N)"))
    a.caption = r"$HN/N \cong H/(H \cap N)$"
    diamond(b, r"S_4\ (24)", r"S_3\ (6)", r"V\ (4)", r"\{e\}\ (1)", (r"\text{index } 6", r"\text{index } 6"))
    b.caption = r"$S_4/V \cong S_3$"
