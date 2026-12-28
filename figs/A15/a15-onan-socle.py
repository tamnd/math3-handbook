"""A15, Chapter 10, fig:onan-socle. An invariant subgroup J of N and the subgroup J G_x of G.

The program checks the picture for G = S_4 with N = V_4 extended to the imprimitive group D_4 on 4 points: there N = C_4 is
transitive, N_x = 1, and the invariant subgroup J of order 2 gives a group J G_x of order 4 between G_x and G."""

from mhb.figlib import figure


def mul(g, h):
    return tuple(g[i] for i in h)


C4 = [tuple((i + k) % 4 for i in range(4)) for k in range(4)]
D4 = C4 + [tuple((k - i) % 4 for i in range(4)) for k in range(4)]
GX = [g for g in D4 if g[0] == 0]
J = [C4[0], C4[2]]
JGX = {mul(j, g) for j in J for g in GX}
assert [g for g in C4 if g[0] == 0] == [C4[0]] and len(GX) == 2 and len(JGX) == 4 and len(D4) == 8
assert all(mul(g, h) in JGX for g in JGX for h in JGX) and JGX & set(C4) == set(J)

ALT = ("Two columns of three points. The left column has from below N_x, J and N, and the right column has G_x, JG_x and G. "
       "The right column stands higher. Lines join the points of each column, and three slanted lines go up from N_x to G_x, "
       "from J to JG_x and from N to G. The points J and JG_x are open circles, and the lines at them are dashed.")

L = [(0, 0), (0, 1.25), (0, 2.5)]
R = [(3.2, 0.8), (3.2, 2.05), (3.2, 3.3)]


@figure("a15-onan-socle", size=(4.55, 2.5), alt=ALT)
def socle(c):
    for side in (L, R):
        c.segment(side[0], side[1], color="accent", width=1.0, dash="dashed")
        c.segment(side[1], side[2], color="accent", width=1.0, dash="dashed")
    c.segment(L[0], R[0], width=0.9)
    c.segment(L[2], R[2], width=0.9)
    c.segment(L[1], R[1], color="accent", width=1.0, dash="dashed")
    for p, n in zip(L, ("N_x", "J", "N")):
        c.point(p, n, pos="left", r=2.4, hollow=n == "J", color="accent" if n == "J" else "ink")
    for p, n in zip(R, ("G_x", "JG_x", "G")):
        c.point(p, n, pos="right", r=2.4, hollow=n == "JG_x", color="accent" if n == "JG_x" else "ink")
