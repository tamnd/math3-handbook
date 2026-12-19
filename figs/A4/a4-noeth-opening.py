"""A4, Chapter 11, fig:noeth-opening. The staircase of the monomial ideal (x^5, x^3 y, x y^2, y^4) of F[x, y].

The monomial x^a y^b is the point (a, b). The program finds the monomials of the ideal in the box [0, 6] x [0, 5]
(one of the generators divides them), checks that the four generators are minimal, that they are the corners of the
staircase, and that ten monomials lie under it, as the caption says.
"""

from _noeth import member, minimal, monomial, staircase_line, staircase_region, standard

from mhb.figlib import figure

GENS = [(5, 0), (3, 1), (1, 2), (0, 4)]
XM, YM = 6, 5
PTS = [(a, b) for a in range(XM + 1) for b in range(YM + 1)]
assert minimal(GENS) == sorted(GENS)
STD = standard(GENS, (5, 4))
assert len(STD) == 10 and all(not member(GENS, p) for p in STD)
assert {p for p in PTS if not member(GENS, p)} == set(STD)

ALT = ("A grid of points (a, b) with a from 0 to 6 and b from 0 to 5, the monomials x^a y^b. A shaded staircase "
       "region holds the monomials of the ideal, filled dots, and its four corners are marked y^4, x y^2, x^3 y and "
       "x^5. The ten hollow dots under the staircase are the monomials outside the ideal.")

POS = {(0, 4): "above right", (1, 2): "above right", (3, 1): "above right", (5, 0): "above right"}


@figure("a4-noeth-opening", size=(3.2, 2.7), alt=ALT)
def opening(c):
    c.axes(0, XM + 0.4, 0, YM + 0.4, xlabel="a", ylabel="b", xticks=range(XM + 1), yticks=range(1, YM + 1))
    c.region(staircase_region(GENS, XM + 0.4, YM + 0.4), color="accent")
    c.path(staircase_line(GENS, XM + 0.4, YM + 0.4), color="accent", width=0.9)
    for p in PTS:
        inside = member(GENS, p)
        c.point(p, color="accent" if inside else "muted", hollow=not inside, r=1.8)
    for g in GENS:
        c.point(g, color="accent", r=2.6)
        c.label(g, monomial(g), pos=POS[g], size="footnotesize", gap=3.5)
