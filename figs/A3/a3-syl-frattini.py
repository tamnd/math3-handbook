"""A3, Chapter 5, fig:syl-frattini. The diagram of the Frattini argument.

H is normal in G and P is a Sylow p-subgroup of H. The conjugates of P by G stay in H and are Sylow subgroups of H,
so they are conjugate in H, and G = H N_G(P). The program checks the statement on an example: G = S4, H = A4 and
P = V4, a Sylow 2-subgroup of A4, where N_G(P) = S4; and P = <(1 2 3)>, a Sylow 3-subgroup of A4, where
N_G(P) = S3 on {1, 2, 3} and H N_G(P) = A4 S3 = S4.
"""

import itertools

from mhb.figlib import FULL, figure

S4 = list(itertools.permutations(range(4)))


def mul(p, q):
    return tuple(p[q[i]] for i in range(4))


def inv(p):
    r = [0] * 4
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def even(p):
    return sum(1 for i, j in itertools.combinations(range(4), 2) if p[i] > p[j]) % 2 == 0


A4 = [p for p in S4 if even(p)]
E = (0, 1, 2, 3)
c3 = (1, 2, 0, 3)
P = {E, c3, mul(c3, c3)}
N = [g for g in S4 if {mul(mul(g, x), inv(g)) for x in P} == P]
assert len(N) == 6 and {mul(h, n) for h in A4 for n in N} == set(S4)
assert len({mul(h, n) for h in A4 for n in N}) == len(A4) * len(N) // len(set(A4) & set(N))

ALT = ("A diagram of subgroups joined by lines. G is at the top. Below it on the left is the normal subgroup H and on "
       "the right the normalizer N_G(P). Below both is their intersection, the normalizer of P in H, and at the "
       "bottom is P. A note says G = H N_G(P).")


@figure("a3-syl-frattini", size=(FULL * 0.6, 2.4), alt=ALT)
def diagram(c):
    pts = {"G": (0, 3), "H": (-1.1, 1.9), "N": (1.1, 1.6), "I": (0, 0.8), "P": (0, -0.2)}
    labels = {"G": r"$G = H\,N_G(P)$", "H": r"$H \trianglelefteq G$", "N": r"$N_G(P)$",
              "I": r"$N_H(P) = H \cap N_G(P)$", "P": r"$P$, Sylow in $H$"}
    for a, b in [("G", "H"), ("G", "N"), ("H", "I"), ("N", "I"), ("I", "P")]:
        c.segment(pts[a], pts[b], color="muted", width=0.8)
    for k, p in pts.items():
        c.point(p, color="accent" if k in ("G", "P") else "ink", r=2.0)
    c.label(pts["G"], labels["G"], pos="above", size="footnotesize")
    c.label(pts["H"], labels["H"], pos="left", size="footnotesize")
    c.label(pts["N"], labels["N"], pos="right", size="footnotesize")
    c.label(pts["I"], labels["I"], pos="right", size="footnotesize")
    c.label(pts["P"], labels["P"], pos="below", size="footnotesize")
