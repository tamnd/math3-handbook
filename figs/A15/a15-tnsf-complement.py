"""A15, Chapter 4, fig:tnsf-complement. The cosets of the normal 2-complement of D_6, each with one element of a Sylow 2-subgroup.

The elements are pairs (i, j) for r^i s^j."""

from mhb.figlib import WIDE, figure, tint


def mul(a, b):
    return ((a[0] + (-1) ** a[1] * b[0]) % 6, (a[1] + b[1]) % 2)


G = [(i, j) for j in range(2) for i in range(6)]
K = [(0, 0), (2, 0), (4, 0)]
P = [(0, 0), (3, 0), (0, 1), (3, 1)]
assert all(mul(a, b) in K for a in K for b in K) and all(mul(a, b) in P for a in P for b in P)
assert all({mul(g, k) for k in K} == {mul(k, g) for k in K} for g in G)
COS = [[mul(k, p) for k in K] for p in P]
assert sorted(x for col in COS for x in col) == sorted(G) and all(sum(x in P for x in col) == 1 for col in COS)


def name(g):
    i, j = g
    return (("" if i == 0 else "r" if i == 1 else f"r^{i}") + ("s" if j else "")) or "1"


ALT = ("The twelve elements of D6 in four columns with three elements each. The columns are 1, r squared, r to the 4; then r cubed, r to the 5, r; "
       "then s, r squared s, r to the 4 times s; then r cubed s, r to the 5 times s, rs. The lowest element of each column is in a filled box, and these "
       "four form P. The first column is K. Below, four arrows lead to the four cosets K, r cubed K, sK and r cubed sK in a row, the quotient G/K.")


@figure("a15-tnsf-complement", size=(WIDE, 3.0), alt=ALT)
def complement(c):
    dx, dy = 2.0, 0.85
    for i, col in enumerate(COS):
        x = i * dx
        c.rounded_rect(x - 0.72, -0.48, x + 0.72, 2 * dy + 0.48, 0.2, color="accent" if i == 0 else "muted", width=1.6 if i == 0 else 0.8)
        for k, g in enumerate(col):
            assert (g in P) == (k == 0)
            if k == 0:
                c.rounded_rect(x - 0.5, -0.3, x + 0.5, 0.3, 0.1, color="ink", width=0.8, fill=tint("accent", 0.65))
            c.label((x, k * dy), name(g), pos="center", size="small")
        c.arrow((x, -0.62), (x, -1.2), color="muted", width=0.8)
        c.rounded_rect(x - 0.6, -1.85, x + 0.6, -1.3, 0.1, color="muted", width=0.8, fill="white")
        c.label((x, -1.575), ("" if i == 0 else name(P[i])) + "K", pos="center", size="small")
    c.label((0, 2 * dy + 0.75), "K", pos="center", color="accent", size="small")
    c.label((3 * dx + 0.8, 0), "P", pos="right", size="small")
    c.label((3 * dx + 0.8, -1.575), "G/K", pos="right", size="small")
