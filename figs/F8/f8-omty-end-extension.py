"""F8 Chapter 8, fig:omty-end-extension. A proper elementary end extension of a model of PA.

The old model M is the segment of the line from x = 0 to x = 5, and the new model N goes on to x = 10. Old elements
stand at OLD, among them a; new elements stand at NEW, among them the value of c. The program checks that each new
element lies above each old element, which is the definition of an end extension, and that a and c are among the
points.
"""

from mhb.figlib import FULL, figure, tint

OLD = [0.0, 0.6, 1.2, 1.8, 2.6, 3.3, 3.9, 4.5]
NEW = [6.0, 6.7, 7.5, 8.2, 9.0]
A = 3.3
C = 7.5
CUT = 5.25

assert max(OLD) < CUT < min(NEW)
assert A in OLD and C in NEW

ALT = ("A horizontal line. Its left part, shaded, is the old model M, with dots for its elements and one of them "
       "labeled a. The right part holds the new elements of N, among them c; all of them lie to the right of M. A "
       "brace under the whole line is labeled N.")


@figure("f8-omty-end-extension", size=(FULL * 0.85, 1.4), alt=ALT)
def end_extension(c):
    c.rounded_rect(-0.3, -0.3, CUT, 0.58, 0.12, fill=tint("accent", 0.85), color=tint("accent", 0.5), width=0.6)
    c.segment((-0.3, 0), (10.0, 0), color="muted", width=0.6, arrow="->")
    for x in OLD:
        c.point((x, 0), r=1.6, color="accent" if x == A else "ink")
    for x in NEW:
        c.point((x, 0), r=1.6, color="accent" if x == C else "ink")
    c.label((A, 0), "a", pos="above", size="footnotesize", gap=4)
    c.label((C, 0), "c", pos="above", size="footnotesize", gap=4)
    c.label((CUT / 2, 0.58), r"\mathfrak{M}", pos="above", size="footnotesize", gap=3)
    c.text(((CUT + 10) / 2, 0.3), "new elements", pos="above", size="footnotesize", gap=8)
    c.brace((10.0, -0.45), (-0.3, -0.45), r"\mathfrak{N}", size="footnotesize")
