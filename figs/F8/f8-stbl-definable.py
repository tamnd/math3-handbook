"""F8, Chapter 12, fig:stbl-definable. The type of a new element in the class of m, and its definition.

The program holds a finite part of an equivalence relation. It computes the set of the b in M with a E b for the new
element a, and checks that this is the class of m, although a is not in M.
"""

from mhb.figlib import FULL, figure, tint

CLASSES, COLS = 4, 6
M = {(row, col): row for row in range(CLASSES) for col in range(COLS)}
m, a, ROW = (1, 1), "a", 1
cls = dict(M)
cls[a] = ROW
DEF = {b for b in M if cls[b] == cls[a]}
assert a not in M and DEF == {b for b in M if M[b] == M[m]} and len(DEF) == COLS

ALT = ("A box M with four rows of points, one row for each class. The second row is shaded and contains a point m. The "
       "row goes on outside the box to the right, and there lies a new point a. The shaded part inside the box is the "
       "definition of the type of a for the relation E.")


@figure("f8-stbl-definable", size=(FULL * 0.68, 1.75), alt=ALT)
def definable(c):
    h, w = 0.8, 0.85
    c.polygon([(0, -ROW * h), (COLS * w, -ROW * h), (COLS * w, -(ROW + 1) * h), (0, -(ROW + 1) * h)],
              fill=tint("accent", 0.75), color="light", width=0.3)
    for r in range(1, CLASSES):
        c.segment((0, -r * h), (COLS * w, -r * h), color="muted", width=0.5)
    c.polygon([(0, 0), (COLS * w, 0), (COLS * w, -CLASSES * h), (0, -CLASSES * h)], color="ink", width=0.9)
    for (r, k) in M:
        c.point(((k + 0.5) * w, -(r + 0.5) * h), r=2.0, color="accent" if (r, k) == m else "ink")
    mx, my = (m[1] + 0.5) * w, -(m[0] + 0.5) * h
    c.label((mx + 0.3, my + 0.05), "m", pos="center", size="small", color="accent")
    x1 = COLS * w
    for k in (0, 1):
        c.segment((x1 + 0.08, -(ROW + k) * h), (x1 + 1.75, -(ROW + k) * h), color="muted", width=0.6, dash="dashed")
    c.point((x1 + 0.95, my), r=2.4, color="accent", hollow=True)
    c.label((x1 + 1.3, my + 0.02), "a", pos="center", size="small", color="accent")
    c.label((0.3, 0.3), "M", pos="center", size="small")
    c.label((-1.0, my), "y \\mathrel{E} m", pos="center", size="small", color="accent")
