"""G12, Chapter 4, fig:lcor-groups.

The five subgroups of the center of SU(2) x SU(2) and the quotients.

The program lists the subgroups of {1, -1} x {1, -1}, checks that there are five, that the exchange of the two factors joins
exactly two of them, and that the lines of the figure are the pairs with index 2.
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure

Z = list(product((1, -1), repeat=2))
mul = lambda a, b: (a[0] * b[0], a[1] * b[1])
SUB = [frozenset(s) for n in (1, 2, 4) for s in combinations(Z, n)
       if (1, 1) in s and all(mul(a, b) in s for a in s for b in s)]
assert len(SUB) == 5
swap = lambda s: frozenset((b, a) for a, b in s)
ONE, L, R, DIAG, ALL = (frozenset(s) for s in (
    [(1, 1)], [(1, 1), (-1, 1)], [(1, 1), (1, -1)], [(1, 1), (-1, -1)], Z))
assert set(SUB) == {ONE, L, R, DIAG, ALL}
assert swap(L) == R and all(swap(s) == s for s in (ONE, DIAG, ALL))
NODES = {ONE: ((3.6, 3.3), r"SU(2) \times SU(2)", r"\Gamma = \{(+,+)\}"),
         L: ((0, 1.65), r"SO(3) \times SU(2)", r"\Gamma = \{(+,+), (-,+)\}"),
         R: ((3.6, 1.65), r"SU(2) \times SO(3)", r"\Gamma = \{(+,+), (+,-)\}"),
         DIAG: ((7.2, 1.65), r"SO(4)", r"\Gamma = \{(+,+), (-,-)\}"),
         ALL: ((3.6, 0), r"SO(3) \times SO(3)", r"\Gamma = \{(\pm,\pm)\}")}
EDGES = [(a, b) for a in SUB for b in SUB if a < b and len(b) == 2 * len(a)]
assert len(EDGES) == 6
ALT = ("SU(2) x SU(2) at the top, with lines down to SO(3) x SU(2), SU(2) x SO(3) and SO(4). These have lines down to "
       "SO(3) x SO(3). A dashed line joins SO(3) x SU(2) and SU(2) x SO(3). Under each group is the subgroup of the center.")


@figure("g12-lcor-groups", size=(FULL, 2.6), alt=ALT)
def groups(ax):
    for a, b in EDGES:
        (x0, y0), (x1, y1) = NODES[a][0], NODES[b][0]
        s = (x1 - x0) * 0.16
        ax.path([(x0 + s, y0 - 0.55), (x1 - s, y1 + 0.32)], color="ink", width=0.8)
    ax.path([(1.05, 1.65), (2.55, 1.65)], color="accent", width=1.0, dash="dashed")
    for (x, y), name, sub in NODES.values():
        ax.label((x, y), name, pos="center")
        ax.label((x, y - 0.34), sub, pos="center", size="footnotesize", color="muted")
