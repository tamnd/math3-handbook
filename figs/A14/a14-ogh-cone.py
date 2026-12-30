"""A14, Chapter 5, fig:ogh-cone. The points of Z x Z with |a|, |b| <= 3. The points of the positive cone of the
lexicographic order, a > 0, or a = 0 and b >= 0, are solid and in color; the others are hollow. Checked by the
asserts: the cone and its negative meet only in (0, 0) and together cover all the points drawn."""

from mhb.figlib import figure

R = range(-3, 4)
PTS = [(a, b) for a in R for b in R]
CONE = {p for p in PTS if p[0] > 0 or (p[0] == 0 and p[1] >= 0)}
NEG = {(-a, -b) for (a, b) in CONE}
assert CONE & NEG == {(0, 0)}
assert CONE | NEG == set(PTS)

ALT = ("A seven by seven grid of integer points around the origin. The points with positive first coordinate and the "
       "points on the vertical axis at or above the origin are solid and in color; all other points are hollow.")


@figure("a14-ogh-cone", size=(2.6, 2.6), alt=ALT)
def cone(c):
    s = 0.6
    c.segment((-3.5 * s, 0), (3.5 * s, 0), color="muted", width=0.4)
    c.segment((0, -3.5 * s), (0, 3.5 * s), color="muted", width=0.4)
    for p in PTS:
        if p in CONE:
            c.point((p[0] * s, p[1] * s), r=1.7, color="accent")
        else:
            c.point((p[0] * s, p[1] * s), r=1.4, hollow=True, color="ink")
    c.label((3.5 * s, 0), "a", pos="below", size="scriptsize")
    c.label((0, 3.5 * s), "b", pos="left", size="scriptsize")
