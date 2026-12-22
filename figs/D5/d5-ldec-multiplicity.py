"""D5, Chapter 13, fig:ldec-multiplicity. The six Hasse derivatives of order less than 3, as a triangle of lattice points.

A point (u, v) stands for the coefficient of x^u y^v in Q(x + a, y + b). The program counts 3 * 4 / 2 = 6 of them.
"""

from mhb.figlib import HALF, figure

ZERO = [(u, v) for u in range(5) for v in range(5) if u + v < 3]
assert len(ZERO) == 6

ALT = ("Lattice points with u = 0 to 4 across and v = 0 to 4 upward. The six points with u + v at most 2 are filled and "
       "lie in a shaded triangle. The others are hollow.")


@figure("d5-ldec-multiplicity", size=(HALF * 1.1, 2.3), aspect="equal", alt=ALT)
def draw(c):
    c.region([(-0.35, -0.35), (2.75, -0.35), (-0.35, 2.75)], color="accent")
    for u in range(5):
        for v in range(5):
            ok = (u, v) in ZERO
            c.point((u, v), color="ink" if ok else "muted", hollow=not ok, r=2.2 if ok else 1.7)
        c.label((u, -0.4), str(u), pos="below", size="scriptsize", color="muted")
        c.label((-0.4, u), str(u), pos="left", size="scriptsize", color="muted")
    c.label((4.45, 0), "u", pos="right", size="footnotesize")
    c.label((0, 4.35), "v", pos="above", size="footnotesize")
