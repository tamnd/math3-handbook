"""A4, Chapter 11, fig:noeth-primary-xy. The decomposition (x^2, xy) = (x) cap (x^2, y) as sets of monomials.

A monomial ideal is the set of the monomials it contains, and the intersection of two monomial ideals is the
intersection of these sets. The program checks on the box [0, 4] x [0, 3] that a monomial lies in (x^2, xy) exactly
when it lies in (x) and in (x^2, y).
"""

from _noeth import member, staircase_region

from mhb.figlib import FULL, figure

XM, YM = 4, 3
X = [(1, 0)]
XY = [(0, 1), (2, 0)]
BOTH = [(1, 1), (2, 0)]
BOX = [(a, b) for a in range(XM + 1) for b in range(YM + 1)]
assert all(member(BOTH, m) == (member(X, m) and member(XY, m)) for m in BOX)
assert sum(not member(BOTH, m) for m in BOX) == YM + 1 + 1          # the column a = 0 and the point x

ALT = ("Three panels, each a grid of points (a, b) with a from 0 to 4 and b from 0 to 3. Left, (x): the points with "
       "a at least 1 are shaded. Middle, (x^2, y): the points with a at least 2 or b at least 1 are shaded, so only "
       "(0, 0) and (1, 0) are outside. Right, (x^2, xy): the shaded points are those with a at least 2, or with a at "
       "least 1 and b at least 1; outside are the column a = 0 and the point (1, 0).")

TITLES = ["(x)", "(x^2, y)", "(x^2, xy)"]


def panel(c, gens, title):
    c.axes(0, XM + 0.5, 0, YM + 0.5, xlabel="a", ylabel="b", xticks=range(XM + 1), yticks=range(1, YM + 1))
    c.region(staircase_region(gens, XM + 0.5, YM + 0.5), color="accent")
    for m in BOX:
        if member(gens, m):
            c.point(m, color="accent", r=1.7)
        else:
            c.point(m, hollow=True, color="muted", r=1.7)
    c.label((XM / 2, YM + 0.9), title, pos="center", size="small")


@figure("a4-noeth-primary-xy", size=(FULL, 1.75), panels=3, alt=ALT)
def primary_xy(a, b, d):
    for c, gens, t in zip((a, b, d), (X, XY, BOTH), TITLES):
        panel(c, gens, t)
