"""A5, Chapter 8, fig:kumm-f20-lattices. The subgroups of F_20 and the fields of Q(5th root of 2, zeta_5).

F_20 is the group of maps k -> a k + b of Z/5 with a != 0. Up to conjugacy its subgroups are 1, C_2 = {k -> +-k},
C_4 = {k -> a k}, T = {k -> k + b}, D_5 = {k -> +-k + b} and F_20. The fixed fields are L, Q(alpha, sqrt 5),
Q(alpha), Q(zeta), Q(sqrt 5) and Q, of degrees 20/|H| over Q. The program builds F_20 as pairs (a, b), checks the
orders, the inclusions drawn as edges and their indices, which of the subgroups are normal, and that C_2 and C_4
have five conjugates each.
"""

from mhb.figlib import figure

G = [(a, b) for a in range(1, 5) for b in range(5)]


def mul(s, t):  # s after t
    return (s[0] * t[0] % 5, (s[0] * t[1] + s[1]) % 5)


def inv(s):
    a = pow(s[0], -1, 5)
    return (a, (-a * s[1]) % 5)


SUB = {"1": {(1, 0)}, "C2": {(1, 0), (4, 0)}, "C4": {(a, 0) for a in range(1, 5)},
       "T": {(1, b) for b in range(5)}, "D5": {(a, b) for a in (1, 4) for b in range(5)}, "G": set(G)}
ORDER = {k: len(v) for k, v in SUB.items()}
assert ORDER == {"1": 1, "C2": 2, "C4": 4, "T": 5, "D5": 10, "G": 20}
for v in SUB.values():
    assert all(mul(s, t) in v for s in v for t in v)
EDGES = [("1", "C2"), ("C2", "C4"), ("C4", "G"), ("C2", "D5"), ("1", "T"), ("T", "D5"), ("D5", "G")]
for lo, hi in EDGES:
    assert SUB[lo] <= SUB[hi]


def conj(h, g):
    return frozenset(mul(mul(g, s), inv(g)) for s in h)


NORMAL = {k for k, v in SUB.items() if all(conj(v, g) == frozenset(v) for g in G)}
assert NORMAL == {"1", "T", "D5", "G"}
assert len({conj(SUB["C2"], g) for g in G}) == 5 and len({conj(SUB["C4"], g) for g in G}) == 5

GROUPS = {"1": r"1", "C2": r"\{\pm k\}", "C4": r"\{ak\}", "T": r"T", "D5": r"D_5", "G": r"F_{20}"}
FIELDS = {"1": r"L", "C2": r"\mathbb{Q}(\alpha, \sqrt5)", "C4": r"\mathbb{Q}(\alpha)", "T": r"\mathbb{Q}(\zeta)",
          "D5": r"\mathbb{Q}(\sqrt5)", "G": r"\mathbb{Q}"}
POS = {"G": (0, 0), "D5": (-0.55, 1), "C4": (0.55, 1.35), "T": (-0.55, 2.2), "C2": (0.55, 2.35), "1": (0, 3.4)}
ALT = ("Two lattices side by side. Left, the subgroups of F 20 up to conjugacy, F 20 at the bottom and 1 at the top: "
       "lines lead up from F 20 to D 5, of order 10, and to the maps k to a k, of order 4; from D 5 to T, of order "
       "5, and to the maps k to plus or minus k, of order 2; from the maps k to a k to those of order 2; and from T "
       "and the order 2 subgroup to 1. Edges carry the indices 2 or 5. Right, the fields in the same places: Q at "
       "the bottom, then Q of root 5 and Q of alpha, then Q of zeta and Q of alpha and root 5, and L at the top, "
       "with the degrees. The normal subgroups 1, T, D 5, F 20 and their fields are in the accent colour; the "
       "subgroups of orders 2 and 4 are marked as one of 5 conjugates.")


def draw(c, x0, names, sub):
    for lo, hi in EDGES:
        (a, b), (p, q) = POS[hi], POS[lo]
        c.segment((x0 + a, b + 0.2), (x0 + p, q - 0.2), color="muted", width=0.6)
        c.label((x0 + (a + p) / 2, (b + q) / 2), str(ORDER[hi] // ORDER[lo]), pos="center", size="scriptsize",
                color="muted", halo=True)
    for k, (x, y) in POS.items():
        col = "accent" if k in NORMAL else "ink"
        c.label((x0 + x, y), names[k], pos="center", size="footnotesize", color=col)
        c.label((x0 + x, y), sub(k), pos="right", size="scriptsize", color="muted", gap=14 if k in ("C2", "D5")
                else 9)


@figure("a5-kumm-f20-lattices", size=(5.3, 2.9), alt=ALT)
def lattices(c):
    draw(c, -1.7, GROUPS, lambda k: str(ORDER[k]) + (r"\ (\times 5)" if k in ("C2", "C4") else ""))
    draw(c, 1.5, FIELDS, lambda k: str(20 // ORDER[k]))
    c.arrow((-0.55, 1.7), (0.35, 1.7), color="accent", both=True)
