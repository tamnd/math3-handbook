"""D7, Chapter 12, fig:hcon-link. The triples x < y < x + y in {1, ..., 7} with the number 1, and the pairs that are left without
1. Checked: there are five such triples of nine, and the pairs are the edges of the path 2, 3, ..., 7."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

TRIPLES = [(x, y, x + y) for x in range(1, 8) for y in range(x + 1, 8) if x + y <= 7]
WITH = [t for t in TRIPLES if 1 in t]
PAIRS = [tuple(v for v in t if v != 1) for t in WITH]
assert len(TRIPLES) == 9 and len(WITH) == 5
assert PAIRS == [(v, v + 1) for v in range(2, 7)]
AT = {1: (4.5, 1.9)} | {v: (float(v), 0.0) for v in range(2, 8)}

ALT = ("Two panels. On the left the point 1 is above a row of the points 2 to 7, and five shaded triangles join it to 2 and 3, to 3 "
       "and 4, to 4 and 5, to 5 and 6, and to 6 and 7. On the right the points 2 to 7 are in a row, and five lines join each point "
       "to the next. Above that row a hollow point has the label 1 in I.")


@figure("d7-hcon-link", size=(FULL, 1.75), panels=2, aspect="equal", alt=ALT)
def draw(p, q):
    for i, t in enumerate(WITH):
        pts = [AT[v] for v in t]
        p.region(pts, color="accent" if i % 2 == 0 else "grey", k=0.75)
        p.polygon(pts, color="muted", width=style.CTRL)
    for v, at in AT.items():
        p.point(at, str(v), pos="above" if v == 1 else "below", r=2.2, size="footnotesize")
    for a, b in PAIRS:
        q.polyline([AT[a], AT[b]], color="accent", width=style.CURVE)
    for v in range(2, 8):
        q.point(AT[v], str(v), pos="below", r=2.2, size="footnotesize")
    q.point(AT[1], "1 \\in I", pos="right", color="muted", hollow=True, r=2.2, size="footnotesize")
