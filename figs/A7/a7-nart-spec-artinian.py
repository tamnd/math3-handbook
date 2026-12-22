"""A7, Chapter 3, fig:nart-spec-artinian. The three points of Spec Q[x]/(x^3 (x - 1) (x^2 + 1)^2).

Each point is a maximal ideal; the stack of dots above it is the length of the local ring there. The program checks
that the three factors are pairwise coprime, that the lengths are 3, 1, 2, and that the length times the degree of the
residue field adds up to 8, the dimension of the ring over Q.
"""

from mhb.figlib import WIDE, figure, tint

POINTS = [("(x)", 1, 3), ("(x - 1)", 1, 1), ("(x^2 + 1)", 2, 2)]   # (maximal ideal, residue degree, local length)
assert sum(d * e for _, d, e in POINTS) == 3 + 1 + 2 * 2 == 8
# Coprime: x and x - 1 differ by a unit, x^2 + 1 = (x)(x) + 1 and x^2 + 1 = (x - 1)(x + 1) + 2.
assert all(v != 0 for v in (0 ** 2 + 1, 1 ** 2 + 1, 0 - 1))

ALT = ("Three dots on a horizontal line, labeled (x), (x - 1) and (x^2 + 1). Above (x) stands a column of three small "
       "dots, above (x - 1) one, above (x^2 + 1) two, and the dot of (x^2 + 1) is drawn larger, for its residue field "
       "Q(i) of degree 2.")

COL = "accent"


@figure("a7-nart-spec-artinian", size=(WIDE, 1.6), alt=ALT)
def spec_artinian(c):
    c.segment((0.2, 0.0), (4.0, 0.0), color="muted", width=0.4)
    for i, (name, deg, length) in enumerate(POINTS):
        x = 0.8 + 1.3 * i
        c.point((x, 0.0), name, pos="below", color=COL, r=2.4 if deg == 2 else 1.6)
        for k in range(1, length + 1):
            c.point((x, 0.3 * k), color=tint(COL, 0.4), r=1.1)
        c.label((x + 0.15, 0.3 * length), f"\\ell = {length}", pos="right", size="scriptsize", color="muted")
