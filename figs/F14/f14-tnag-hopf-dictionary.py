"""F14, Chapter 11, fig:tnag-hopf-dictionary. The maps of a group and the maps of its algebra of functions.

The program checks the four formulas on the group S_3 with functions to the integers.
"""

from itertools import permutations, product

import numpy as np

from mhb.figlib import FULL, figure, style

G = list(permutations(range(3)))
mul = lambda g, h: tuple(g[h[i]] for i in range(3))
inv = lambda g: tuple(g.index(i) for i in range(3))
N = {g: k for k, g in enumerate(G)}
D = np.zeros((6, 6, 6), dtype=int)                       # Delta(e_k) = sum D[i, j, k] e_i (x) e_j for the basis e_k
for g, h in product(G, G):
    D[N[g], N[h], N[mul(g, h)]] = 1
f = np.array([3, -1, 4, 7, 0, 5])
assert all((D @ f)[N[g], N[h]] == f[N[mul(g, h)]] for g, h in product(G, G))
left, right = np.einsum("ijl,lkn->ijkn", D, D), np.einsum("jkl,iln->ijkn", D, D)
assert (left == right).all() and all(mul(inv(g), g) == (0, 1, 2) for g in G)

ROWS = (
    (r"G \times G", "G", "gh", r"\Delta(f)(g, h) = f(gh)", r"\mathcal{O}(G) \otimes \mathcal{O}(G)", r"\mathcal{O}(G)",
     r"\Delta"),
    ("1", "G", "1", r"\varepsilon(f) = f(1)", "K", r"\mathcal{O}(G)", r"\varepsilon"),
    ("G", "G", "g^{-1}", r"S(f)(g) = f(g^{-1})", r"\mathcal{O}(G)", r"\mathcal{O}(G)", "S"),
)
ALT = ("A table with three columns and four rows. Left column, the maps of the group G: the product from G times G to G, the "
       "neutral element from 1 to G, the inverse from G to G, and the associative law (gh)k = g(hk). Right column, with arrows "
       "that go to the left: Delta from O(G) to O(G) tensor O(G), epsilon from O(G) to K, S from O(G) to O(G), and the law "
       "that Delta tensor 1 after Delta is 1 tensor Delta after Delta. Middle column: Delta(f)(g, h) = f(gh), epsilon(f) = "
       "f(1), S(f)(g) = f of the inverse of g, and f((gh)k) = f(g(hk)).")


@figure("f14-tnag-hopf-dictionary", size=(FULL, 2.3), alt=ALT)
def dictionary(a):
    a.text((1.1, 0.95), r"\strut group", size="small", color="accent")
    a.text((5.9, 0.95), r"\strut formula", size="small", color="accent")
    a.text((11.2, 0.95), r"\strut algebra of functions", size="small", color="accent")
    a.path([(-0.9, 0.55), (13.4, 0.55)], color="ink", width=style.CONSTR)
    for i, (p, q, m, formula, s, t, n) in enumerate(ROWS):
        y = -1.05 * i
        a.label((0, y), p, pos="center", size="small")
        a.label((2.4, y), q, pos="center", size="small")
        a.path([(0.75, y), (2.1, y)], color="ink", width=style.VECTOR, arrow="->")
        a.label((1.42, y), m, pos="above", size="footnotesize")
        a.label((5.9, y), formula, pos="center", size="small")
        a.label((9.7, y), s, pos="center", size="small")
        a.label((12.8, y), t, pos="center", size="small")
        a.path([(12.2, y), (10.95, y)], color="accent", width=style.VECTOR, arrow="->")
        a.label((11.57, y), n, pos="above", size="footnotesize", color="accent")
    y = -3.15
    a.path([(-0.9, y + 0.5), (13.4, y + 0.5)], color="light", width=style.CONSTR)
    a.label((1.2, y), "(gh)k = g(hk)", pos="center", size="small")
    a.label((5.9, y), "f((gh)k) = f(g(hk))", pos="center", size="small")
    a.label((11.2, y), r"(\Delta \otimes 1) \Delta = (1 \otimes \Delta) \Delta", pos="center", size="small", color="accent")
