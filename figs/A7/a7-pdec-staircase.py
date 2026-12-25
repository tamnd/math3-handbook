"""A7, Chapter 4, fig:pdec-staircase. The staircases of (x), (x^2, y), (x, y)^2 and (x^2, xy) in k[x, y].

A dot at (a, b) stands for x^a y^b, and the shaded region holds the monomials of the ideal: those that some
generator divides. Filled dots lie in the ideal and hollow dots outside. The program checks on a 6 by 6 grid that
the monomials of (x^2, xy) are those in both (x) and (x^2, y), and also those in both (x) and (x, y)^2.
"""

from mhb.figlib import WIDE, figure, tint

IDEALS = [("(x)", [(1, 0)]), ("(x^2, y)", [(0, 1), (2, 0)]), ("(x, y)^2", [(0, 2), (1, 1), (2, 0)]),
          ("(x^2, xy)", [(1, 1), (2, 0)])]
N = 4


def member(gens, a, b):
    return any(a >= g and b >= h for g, h in gens)


G = {name: gens for name, gens in IDEALS}
for a in range(6):
    for b in range(6):
        i = member(G["(x^2, xy)"], a, b)
        assert i == (member(G["(x)"], a, b) and member(G["(x^2, y)"], a, b))
        assert i == (member(G["(x)"], a, b) and member(G["(x, y)^2"], a, b))
assert not member(G["(x^2, xy)"], 1, 0) and not member(G["(x^2, xy)"], 0, 3)

ALT = ("Four panels of four by four dot grids, x exponents across and y exponents up, each with a shaded region "
       "above and to the right of a staircase. (x): every column but the first. (x^2, y): everything except the "
       "dots 1 and x. (x, y)^2: everything except 1, x and y. (x^2, xy): every column but the first, except the dot "
       "x, which is the overlap of the first panel with the second, and of the first with the third.")

COL = "accent"
S = 0.4
E = 0.3          # the staircase runs E grid units below and left of each generator
TOP = (N - 1) + 0.45


def stair(gens):
    """The region above the generators: the corners go down the steps from the top left."""
    gens = sorted(gens)
    pts = [((gens[0][0] - E) * S, TOP * S)]
    for k, (g, h) in enumerate(gens):
        pts.append(((g - E) * S, (h - E) * S))
        if k + 1 < len(gens):
            pts.append(((gens[k + 1][0] - E) * S, (h - E) * S))
    pts += [(TOP * S, (gens[-1][1] - E) * S), (TOP * S, TOP * S)]
    return pts


@figure("a7-pdec-staircase", size=(WIDE, 1.6), panels=4, alt=ALT)
def staircase(*cs):
    for c, (name, gens) in zip(cs, IDEALS):
        c.region(stair(gens), color=COL, k=0.75)
        c.path(stair(gens)[:-1], color=tint(COL, 0.4), width=0.7)
        for a in range(N):
            for b in range(N):
                c.point((a * S, b * S), color=COL if member(gens, a, b) else "muted", hollow=not member(gens, a, b))
        c.label((0.5 * (N - 1) * S, -0.25), name, pos="below", size="footnotesize")
