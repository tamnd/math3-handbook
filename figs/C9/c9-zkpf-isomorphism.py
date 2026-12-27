"""C9, Chapter 9, fig:zkpf-isomorphism. Two isomorphic graphs and a random copy between them.

G0 is the house on the vertices 0 to 4: the cycle 0-1-2-3-4-0 with the chord 13. G1 = sigma(G0) for the
permutation sigma = (2, 4, 1, 0, 3), which sends vertex i to sigma[i]. The prover sends H = pi(G0) for
pi = (2, 4, 0, 1, 3). The permutation psi = pi after sigma^-1 sends G1 to the same H. The program builds the three
graphs from the permutations and asserts both equalities.
"""

import math

from mhb.figlib import figure, style, tint

G0 = {(0, 1), (1, 2), (2, 3), (3, 4), (0, 4), (1, 3)}
SIGMA = (2, 4, 1, 0, 3)
PI = (2, 4, 0, 1, 3)


def apply(p, g):
    return {tuple(sorted((p[i], p[j]))) for i, j in g}


SIGMA_INV = tuple(SIGMA.index(i) for i in range(5))
PSI = tuple(PI[SIGMA_INV[i]] for i in range(5))
G1 = apply(SIGMA, G0)
H = apply(PI, G0)
assert G1 == {(0, 1), (0, 3), (0, 4), (1, 4), (2, 3), (2, 4)}
assert H == {(0, 1), (0, 4), (1, 3), (1, 4), (2, 3), (2, 4)}
assert apply(PSI, G1) == H and PSI == (1, 0, 2, 3, 4)

ALT = ("Three graphs on the vertices 0 to 4, each drawn on the corners of a pentagon. On the left G0, a house: the "
       "cycle 0, 1, 2, 3, 4 with the chord 13. On the right G1, with the edges 01, 03, 04, 14, 23, 24. In the middle "
       "the copy H, with the edges 01, 04, 13, 14, 23, 24, drawn in blue. An arrow from G0 to H carries pi, and an "
       "arrow from G1 to H carries pi after sigma inverse.")


def spot(cx, k, r=1.25):
    a = math.radians(90 + 72 * k)
    return (cx + r * math.cos(a), 1.6 + r * math.sin(a))


@figure("c9-zkpf-isomorphism", size=(5.2, 1.9), aspect="equal", alt=ALT)
def isomorphism(c):
    c.view(-1.8, 13.8, -0.6, 3.4)
    for cx, g, name, col in ((0, G0, "G_0", "ink"), (6, H, "H", "accent"), (12, G1, "G_1", "ink")):
        for i, j in sorted(g):
            c.segment(spot(cx, i), spot(cx, j), color=col, width=style.CURVE if col == "accent" else style.VECTOR)
        for k in range(5):
            p = spot(cx, k)
            c.point(p, color=col)
            c.label(p, str(k), pos=(90 + 72 * k), size="footnotesize", gap=3)
        c.label((cx, -0.2), name, pos="below", gap=2)
    c.arrow((1.9, 1.6), (4.1, 1.6), label=r"\pi", pos="above", at=0.5)
    c.arrow((10.1, 1.6), (7.9, 1.6), label=r"\pi \circ \sigma^{-1}", pos="above", at=0.5)
