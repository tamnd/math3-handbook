"""G2, Chapter 1, fig:hax-models. Two small models of the incidence axioms.

(a) Three points and the three lines {A, B}, {A, C}, {B, C}. (b) Four points and the six lines of two points each.
The point D sits inside the triangle ABC, so that the six lines are drawn with no crossing. The program checks that in
each model two points lie on exactly one line.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

T = {"A": (0.0, 0.0), "B": (2.0, 0.0), "C": (1.0, 1.6)}
F = dict(T, D=(1.0, 0.55))
for pts in (T, F):
    lines = list(combinations(pts, 2))
    for p, q in combinations(pts, 2):
        assert sum(1 for l in lines if p in l and q in l) == 1

ALT = ("Two panels. Left: three points A, B, C joined by three segments, the three lines of the model. Right: four "
       "points A, B, C at the corners of a triangle and D inside it, joined by six segments, the six lines of the "
       "model.")

POS = {"A": "below left", "B": "below right", "C": "above", "D": "below"}


@figure("g2-hax-models", size=(FULL, 1.9), panels=2, alt=ALT)
def models(a, b):
    for c, pts in ((a, T), (b, F)):
        for p, q in combinations(pts, 2):
            c.segment(pts[p], pts[q], color="series1")
        for name, p in pts.items():
            c.point(p, name, pos=POS[name])
