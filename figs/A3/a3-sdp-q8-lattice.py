"""A3, Chapter 7, fig:sdp-q8-lattice. The subgroups of D_4 and of Q_8.

D_4 is the group of the square, with r = (1 2 3 4) and s = (2 4). Its ten subgroups are computed as the closures of
pairs of elements. The subgroups <r> and <s> meet in {e}, and <r> is normal, so D_4 is a semidirect product of them.
Q_8 has six subgroups, and every subgroup other than {1} contains -1. So no two nontrivial subgroups of Q_8 meet in
{1}, and Q_8 is not a semidirect product of proper subgroups. The program checks both facts.
"""

from itertools import product

from mhb.figlib import FULL, figure


def pmul(p, q):
    return tuple(p[q[i]] for i in range(4))     # first q, then p


E4 = (0, 1, 2, 3)
R, S = (1, 2, 3, 0), (0, 3, 2, 1)


def closure(gens, mul, e):
    found = [e]
    for x in found:
        for g in gens:
            y = mul(x, g)
            if y not in found:
                found.append(y)
    return frozenset(found)


D4 = closure([R, S], pmul, E4)
DSUB = {closure([x, y], pmul, E4) for x, y in product(D4, D4)}
assert len(D4) == 8 and len(DSUB) == 10
RR = closure([R], pmul, E4)
SS = closure([S], pmul, E4)
assert RR & SS == {E4}

UNIT = {("1", u): (1, u) for u in "1ijk"}
UNIT.update({(u, "1"): (1, u) for u in "1ijk"})
UNIT.update({("i", "i"): (-1, "1"), ("j", "j"): (-1, "1"), ("k", "k"): (-1, "1"), ("i", "j"): (1, "k"),
             ("j", "k"): (1, "i"), ("k", "i"): (1, "j"), ("j", "i"): (-1, "k"), ("k", "j"): (-1, "i"),
             ("i", "k"): (-1, "j")})


def qmul(a, b):
    s, u = UNIT[(a[1], b[1])]
    return (a[0] * b[0] * s, u)


Q8 = [(s, u) for u in "1ijk" for s in (1, -1)]
QSUB = {closure([x, y], qmul, (1, "1")) for x, y in product(Q8, Q8)}
assert len(QSUB) == 6
assert all((-1, "1") in h for h in QSUB if len(h) > 1)

DPOS = {"D": (0, 3), "R": (0, 2), "V1": (-1.6, 2), "V2": (1.6, 2), "r2": (0, 1), "s": (-2.0, 1), "r2s": (-1.1, 1),
        "rs": (1.1, 1), "r3s": (2.0, 1), "e": (0, 0)}
DNAME = {"D": "D_4", "R": r"\langle r\rangle", "V1": r"\langle r^2, s\rangle", "V2": r"\langle r^2, rs\rangle",
         "r2": r"\langle r^2\rangle", "s": r"\langle s\rangle", "r2s": r"\langle r^2 s\rangle", "rs": r"\langle rs\rangle",
         "r3s": r"\langle r^3 s\rangle", "e": r"\{e\}"}
DEDGES = [("e", "r2"), ("e", "s"), ("e", "r2s"), ("e", "rs"), ("e", "r3s"), ("r2", "R"), ("r2", "V1"), ("r2", "V2"),
          ("s", "V1"), ("r2s", "V1"), ("rs", "V2"), ("r3s", "V2"), ("R", "D"), ("V1", "D"), ("V2", "D")]
assert len(DPOS) == len(DSUB)

QPOS = {"Q": (0, 3), "i": (-1.2, 2), "j": (0, 2), "k": (1.2, 2), "-1": (0, 1), "1": (0, 0)}
QNAME = {"Q": "Q_8", "i": r"\langle i\rangle", "j": r"\langle j\rangle", "k": r"\langle k\rangle",
         "-1": r"\langle -1\rangle", "1": r"\{1\}"}
QEDGES = [("1", "-1"), ("-1", "i"), ("-1", "j"), ("-1", "k"), ("i", "Q"), ("j", "Q"), ("k", "Q")]

ALT = ("Left: the ten subgroups of D4 in four rows, from {e} at the bottom to D4 at the top; the nodes for <r> and <s> "
       "are coloured, and the only node below both of them is {e}. Right: the six subgroups of Q8; the node <-1> is "
       "coloured, and every path from {1} upward passes through it.")


@figure("a3-sdp-q8-lattice", size=(FULL, 2.4), panels=2, ratios=(1.5, 1), alt=ALT)
def lattices(left, right):
    for c, pos, name, edges, mark in ((left, DPOS, DNAME, DEDGES, {"R", "s"}), (right, QPOS, QNAME, QEDGES, {"-1"})):
        for a, b in edges:
            c.segment(pos[a], pos[b], color="muted", width=0.5)
        for key, p in pos.items():
            c.point(p, color="series2" if key in mark else "ink", r=2.2 if key in mark else 1.6)
            side = "above" if p[1] == 3 else "below" if p[1] == 0 else "right" if p[0] >= 0 else "left"
            if c is left and p[1] == 1:
                side = {"r2": "below right", "r2s": "left", "rs": "right"}.get(key, "below")   # off the edges to e
            if c is left and key == "R":
                side = "right"
            c.label(p, name[key], pos=side, size="scriptsize", color="series2" if key in mark else "ink")
    left.caption = r"$D_4$: $\langle r\rangle \cap \langle s\rangle = \{e\}$"
    right.caption = r"$Q_8$: every subgroup $\neq \{1\}$ contains $-1$"
