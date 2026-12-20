"""A3, Chapter 9, fig:jh-butterfly. The Zassenhaus butterfly.

A* is normal in A and B* is normal in B. The diagram shows the subgroups of the lemma, with a line from each to a
larger one. The three thick lines are the three steps whose factors are isomorphic: the left wing, the body and the
right wing, all isomorphic to (A ∩ B)/D with D = (A* ∩ B)(A ∩ B*). The program checks the inclusions and the three
indices on an example in S_4: A = S_4, A* = A_4, B a dihedral group of order 8, B* = V.
"""

from itertools import permutations

from mhb.figlib import FULL, figure


def mul(p, q):
    return tuple(p[q[i]] for i in range(4))


def prod(h, k):
    return frozenset(mul(a, b) for a in h for b in k)


def sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))


S4 = frozenset(permutations(range(4)))
A4 = frozenset(p for p in S4 if sign(p) == 1)
V = frozenset({(0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)})
R = (1, 2, 3, 0)
D4 = frozenset(prod(prod({(0, 1, 2, 3), R, mul(R, R), mul(R, mul(R, R))}, {(0, 1, 2, 3), (2, 1, 0, 3)}), [(0, 1, 2, 3)]))
assert len(D4) == 8 and V <= D4
A, As, B, Bs = S4, A4, D4, V
D = prod(As & B, A & Bs)
NODES = {
    "A": A, "B": B, "AsAB": prod(As, A & B), "BsAB": prod(Bs, A & B), "AB": A & B,
    "AsABs": prod(As, A & Bs), "BsAsB": prod(Bs, As & B), "D": D, "As": As, "Bs": Bs,
    "AsB": As & B, "ABs": A & Bs,
}
EDGES = [("AsAB", "A"), ("BsAB", "B"), ("AB", "AsAB"), ("AB", "BsAB"), ("AsABs", "AsAB"), ("BsAsB", "BsAB"),
         ("D", "AB"), ("D", "AsABs"), ("D", "BsAsB"), ("As", "AsABs"), ("Bs", "BsAsB"), ("AsB", "D"),
         ("ABs", "D"), ("AsB", "As"), ("ABs", "Bs")]
assert all(NODES[a] <= NODES[b] for a, b in EDGES)
WINGS = [("AsABs", "AsAB"), ("D", "AB"), ("BsAsB", "BsAB")]
idx = {len(NODES[b]) // len(NODES[a]) for a, b in WINGS}
assert idx == {2}

POS = {"A": (0, 5), "B": (6, 5), "AsAB": (1, 4), "BsAB": (5, 4), "AB": (3, 3.2), "AsABs": (1, 2), "BsAsB": (5, 2),
       "D": (3, 1.2), "As": (0, 1), "Bs": (6, 1), "AsB": (2, 0), "ABs": (4, 0)}
LAB = {"A": "A", "B": "B", "AsAB": r"A^*(A \cap B)", "BsAB": r"B^*(A \cap B)", "AB": r"A \cap B",
       "AsABs": r"A^*(A \cap B^*)", "BsAsB": r"B^*(A^* \cap B)", "D": "D", "As": "A^*", "Bs": "B^*",
       "AsB": r"A^* \cap B", "ABs": r"A \cap B^*"}
SIDE = {"A": "above", "B": "above", "AsAB": "left", "BsAB": "right", "AB": "above", "AsABs": "left",
        "BsAsB": "right", "D": "below", "As": "left", "Bs": "right", "AsB": "below", "ABs": "below"}

ALT = ("A diagram of twelve subgroups in the shape of a butterfly. A and B are at the top corners. Below A are "
       "A*(A ∩ B) and A*(A ∩ B*), below B are B*(A ∩ B) and B*(A* ∩ B), and in the middle are A ∩ B and below it D, "
       "the product of A* ∩ B and A ∩ B*. A* and B* are at the lower corners, and A* ∩ B and A ∩ B* at the bottom. "
       "Three thick lines, from A*(A ∩ B) down to A*(A ∩ B*), from A ∩ B down to D, and from B*(A ∩ B) down to "
       "B*(A* ∩ B), mark the three isomorphic factor groups.")


GAP = {"AB": 5.0, "D": 3.2}     # these two labels sit between two edges that open away from them


@figure("a3-jh-butterfly", size=(FULL, 3.0), alt=ALT)
def butterfly(c):
    for a, b in EDGES:
        if (a, b) in WINGS:
            c.segment(POS[a], POS[b], color="series1", width=2.0)
        else:
            c.segment(POS[a], POS[b], color="muted", width=0.7)
    for k, p in POS.items():
        c.point(p, color="ink", r=1.9)
        c.label(p, LAB[k], pos=SIDE[k], size="footnotesize", gap=GAP.get(k, 2.2))
