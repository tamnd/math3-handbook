"""A15, Chapter 7, fig:gfit-star. The layer, the Fitting subgroup and the centralizer of their product.

The program checks the orders for A_5 x S_4 and that the centralizer of A_5 x V_4 is V_4."""

from itertools import permutations

from mhb.figlib import WIDE, figure


def mul(g, h):
    return tuple(g[i] for i in h)


def even(g):
    return sum(g[i] > g[j] for i in range(len(g)) for j in range(i + 1, len(g))) % 2 == 0


S4 = list(permutations(range(4)))
A5 = [g for g in permutations(range(5)) if even(g)]
V4 = [g for g in S4 if even(g) and mul(g, g) == (0, 1, 2, 3)]


def centralizer(group, sub):
    return [g for g in group if all(mul(g, h) == mul(h, g) for h in sub)]


# in a direct product the centralizer of a product of subgroups is the product of the two centralizers
assert len(centralizer(A5, A5)) == 1 and sorted(centralizer(S4, V4)) == sorted(V4)
ORDERS = {"G": len(A5) * len(S4), "S": len(A5) * len(V4), "E": len(A5), "F": len(V4),
          "ZF": len(centralizer(V4, V4)), "ZE": len(centralizer(A5, A5)), "1": 1}
assert ORDERS == {"G": 1440, "S": 240, "E": 60, "F": 4, "ZF": 4, "ZE": 1, "1": 1}

POS = {"G": (0, 4.5), "S": (0, 3.5), "E": (-1.7, 2.1), "F": (1.35, 2.5), "ZF": (1.35, 1.35), "ZE": (0, 0.55),
       "1": (0, -0.35)}
LINES = [("G", "S"), ("S", "E"), ("S", "F"), ("F", "ZF"), ("E", "ZE"), ("ZF", "ZE"), ("ZE", "1")]
NAMES = {"G": ("G", "right"), "S": (r"F^* = EF", "right"), "E": ("E", "left"), "F": ("F", "right"),
         "ZF": (r"Z(F) = C_G(F^*)", "right"), "ZE": (r"Z(E) = E \cap F", "below right"), "1": ("1", "right")}
ALT = ("A diagram of subgroups with their orders for A5 x S4. At the top is G, 1440, and below it F* = EF, 240. From F* one line "
       "goes down on the left to E, 60. On the right a line goes to F, 4, and from there to Z(F), the centralizer of F* in G, 4. "
       "Lines from E and from Z(F) meet at Z(E), the intersection of E and F, 1. Below it is the group 1.")


@figure("a15-gfit-star", size=(WIDE, 2.9), alt=ALT)
def star(c):
    for a, b in LINES:
        c.segment(POS[a], POS[b], width=0.9)
    for k, p in POS.items():
        n, pos = NAMES[k]
        hot = k in ("S", "ZF")
        c.point(p, n if k == "1" else rf"{n}\;({ORDERS[k]})", pos=pos, r=2.6 if hot else 2.2, color="accent" if hot else "ink")
