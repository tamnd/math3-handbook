"""A6, Chapter 14, fig:mrt-lattices. Matched lattices of submodules over F_2.

Left: the lattice of F_2^2 over M_2(F_2) (two submodules) beside the lattice of F_2 over F_2 (two subspaces). Right:
the lattice of left ideals of M_2(F_2) beside the lattice of subspaces of F_2^2: the bottom, three middle elements and
the top. The program finds the left ideals of M_2(F_2) by brute force: it lists the 67 subspaces of F_2^4 = M_2(F_2)
as spans of at most 4 matrices, keeps those closed under left multiplication by the 16 matrices, and checks that 5
remain. It checks
that each is the set L^2 of the matrices whose rows lie in a subspace L of F_2^2, and that the column module F_2^2 has
only the submodules 0 and F_2^2.
"""

from itertools import product

import numpy as np

from mhb.figlib import FULL, figure

MATS = [np.array(m).reshape(2, 2) for m in product((0, 1), repeat=4)]
VECS = [np.array(v) for v in product((0, 1), repeat=2)]


def key(a):
    return tuple(int(x) for x in np.ravel(a) % 2)


def span(vs):
    """The subspace over F_2 spanned by vectors given as tuples."""
    out = {tuple(0 for _ in vs[0])}
    for v in vs:
        out |= {tuple((x + y) % 2 for x, y in zip(w, v)) for w in out}
    return frozenset(out)


def subspaces(elems):
    return {span([key(e) for e in vs]) for k in range(1, len(elems[0].ravel()) + 1)
            for vs in product(elems, repeat=k)}


ALL4 = subspaces(MATS)
assert len(ALL4) == 67                                                 # the subspaces of F_2^4
IDEALS = [S for S in ALL4 if all(key(a @ np.array(x).reshape(2, 2)) in S for a in MATS for x in S)]
assert len(IDEALS) == 5
SUBSPACES = subspaces(VECS)
assert len(SUBSPACES) == 5                                             # 0, three lines, F_2^2
for L in SUBSPACES:                                                    # the ideal L^2: rows in L
    rows = frozenset(key(m) for m in MATS if key(m[0]) in L and key(m[1]) in L)
    assert rows in IDEALS
COLUMN = [S for S in SUBSPACES if all(key(a @ np.array(x)) in S for a in MATS for x in S)]
assert len(COLUMN) == 2                                                # F_2^2 over M_2(F_2) is simple
LINES = [r"\langle(1,0)\rangle", r"\langle(0,1)\rangle", r"\langle(1,1)\rangle"]

ALT = ("Left: two short vertical chains, each of two dots: 0 and F 2 squared over M 2 of F 2, and 0 and F 2 over F "
       "2, joined by dashed matching lines. Right: two diamonds of five dots. The left diamond has 0 at the bottom, "
       "three left ideals L squared in the middle and M 2 of F 2 at the top. The right diamond has 0, the three "
       "lines spanned by (1,0), (0,1) and (1,1), and F 2 squared. Dashed lines join the two top dots and the two "
       "bottom dots.")


def diamond(c, x, names, color):
    top, mids, bot = (x, 2.0), [(x - 0.8, 1.0), (x, 1.0), (x + 0.8, 1.0)], (x, 0.0)
    for m in mids:
        c.segment(bot, m, color="muted", width=0.5)
        c.segment(m, top, color="muted", width=0.5)
    c.point(bot, names[0], pos="below", color=color)
    for m, n in zip(mids, names[1:4]):
        c.point(m, n, pos="left", color=color, size="footnotesize")
    c.point(top, names[4], pos="above", color=color)


@figure("a6-mrt-lattices", size=(FULL, 2.4), alt=ALT)
def lattices(c):
    for x, top, col in ((0.0, r"\mathbb{F}_2^2", "accent"), (1.0, r"\mathbb{F}_2", "ink")):
        c.segment((x, 0.5), (x, 1.5), color="muted", width=0.5)
        c.point((x, 0.5), "0", pos="below", color=col)
        c.point((x, 1.5), top, pos="above", color=col)
    for y in (0.5, 1.5):
        c.segment((0.1, y), (0.9, y), color="light", width=0.5, dash="dashed")
    diamond(c, 3.0, ["0", r"L_1^2", r"L_2^2", r"L_3^2", r"M_2(\mathbb{F}_2)"], "accent")
    diamond(c, 5.6, ["0", *LINES, r"\mathbb{F}_2^2"], "ink")
    for y in (0.0, 2.0):
        c.segment((3.15, y), (5.45, y), color="light", width=0.5, dash="dashed")
