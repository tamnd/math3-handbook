"""D5, Chapter 13, fig:ldec-monomials. The monomials x^i y^j with i + 3j <= 12, as lattice points under a line.

The program counts them, 35, and checks the closed formula and that D = 11 gives only 30.
"""

from mhb.figlib import FULL, figure

GOOD = {(i, j) for i in range(16) for j in range(7) if i + 3 * j <= 12}
assert len(GOOD) == 35 == 5 * 13 - 3 * 4 * 5 // 2 and len([p for p in GOOD if p[0] + 3 * p[1] <= 11]) == 30

ALT = ("Lattice points with i = 0 to 14 across and j = 0 to 5 upward. The points on and below the line from (12, 0) to "
       "(0, 4) are filled. The rows have 13, 10, 7, 4 and 1 filled points. The other points are hollow.")


@figure("d5-ldec-monomials", size=(FULL * 0.72, 2.2), aspect="auto", alt=ALT)
def draw(c):
    c.region([(0, 0), (12, 0), (0, 4)], color="accent")
    c.segment((0, 4), (12, 0), color="accent", width=1.0)
    for i in range(15):
        for j in range(6):
            ok = (i, j) in GOOD
            c.point((i, j), color="ink" if ok else "muted", hollow=not ok, r=1.8 if ok else 1.3)
        if i % 3 == 0:
            c.label((i, -0.25), str(i), pos="below", size="scriptsize", color="muted")
    for j in range(6):
        c.label((-0.35, j), str(j), pos="left", size="scriptsize", color="muted")
    c.label((6.4, 2.05), "i + 3j = 12", pos="above right", size="footnotesize", color="accent")
    c.label((14.6, 0), "i", pos="right", size="footnotesize")
    c.label((0, 5.25), "j", pos="above", size="footnotesize")
