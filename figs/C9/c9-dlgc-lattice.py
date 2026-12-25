"""C9, Chapter 6, fig:dlgc-lattice. The period lattice of f(s, t) = g^s h^(-t) for the group of order 11 in (Z/23)^x.

The program takes g = 2, which has order 11 modulo 23, and h = 8 = 2^3. It asserts that f(s, t) = 1 exactly on the
lattice L = {(s, t) : s = 3t mod 11} inside the window, that (11, 0) and (3, 1) lie in L with determinant 11, that
f(5, 1) = f(8, 2) = 4, and that the pairs (c, d) with 3c + d = 0 mod 11 are the 11 pairs orthogonal to L mod 11.
"""

from mhb.figlib import figure

P, Q, G, X = 23, 11, 2, 3
H = pow(G, X, P)
assert H == 8 and pow(G, Q, P) == 1 and all(pow(G, k, P) != 1 for k in range(1, Q))
HINV = pow(H, -1, P)


def f(s, t):
    return pow(G, s, P) * pow(HINV, t, P) % P


S1, T1 = 22, 5
PTS = [(s, t) for s in range(S1 + 1) for t in range(T1 + 1)]
LAT = [(s, t) for s, t in PTS if f(s, t) == 1]
assert LAT == [(s, t) for s, t in PTS if (s - X * t) % Q == 0]
assert f(11, 0) == 1 and f(3, 1) == 1 and 11 * 1 - 0 * 3 == Q
assert f(5, 1) == f(8, 2) == 4
DUAL = [(c, d) for c in range(Q) for d in range(Q) if all((c * s + d * t) % Q == 0 for s, t in LAT)]
assert DUAL == [(c, (-X * c) % Q) for c in range(Q)]

ALT = ("Integer points (s, t) with s from 0 to 22 and t from 0 to 5, drawn as faint dots. The points with s congruent "
       "to 3t modulo 11 are dark: (0, 0), (11, 0), (22, 0), (3, 1), (14, 1), (6, 2), (17, 2) and so on, one row "
       "shifted 3 to the right of the row below. Arrows from the origin to (11, 0) and to (3, 1) form a basis, and the "
       "parallelogram they span is shaded. Two hollow points (5, 1) and (8, 2) carry the label f = 4; their "
       "difference (3, 1) lies in the lattice.")


@figure("c9-dlgc-lattice", size=(4.6, 1.9), alt=ALT)
def lattice(c):
    c.axes(-1, S1 + 0.6, -1, T1 + 0.6, xlabel="s", ylabel="t", xticks=(0, 3, 6, 11, 14, 22),
           yticks=(0, 1, 2, 3, 4, 5), origin=(-1, -1), zero="")
    c.region([(0, 0), (11, 0), (14, 1), (3, 1)], color="accent")
    c.scatter([p for p in PTS if p not in LAT], color="light", r=0.9)
    c.scatter(LAT, color="accent", r=1.8)
    c.arrow((0, 0), (11, 0), color="ink")
    c.label((11, 0), "(11, 0)", pos="below right", size="scriptsize", gap=3)
    c.arrow((0, 0), (3, 1), color="ink")
    c.label((3, 1), "(3, 1)", pos="above left", size="scriptsize", gap=3)
    for p in ((5, 1), (8, 2)):
        c.point(p, hollow=True, r=2.2, color="ink")
    c.label((8, 2), "f = 4", pos="above right", size="scriptsize", gap=3)
    c.label((5, 1), "f = 4", pos="above", size="scriptsize", gap=3)
