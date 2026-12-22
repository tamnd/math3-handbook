"""A9, Chapter 2, fig:sltw-weight-diagram. The weights of V(4) + 2 V(2) + V(1) + V(0) as stacked dots."""

from mhb.figlib import FULL, figure

SUMMANDS = [4, 2, 2, 1, 0]
MULT = {w: sum(1 for m in SUMMANDS if abs(w) <= m and (m - w) % 2 == 0) for w in range(-4, 5)}
assert [MULT[w] for w in range(-4, 5)] == [1, 0, 3, 1, 4, 1, 3, 0, 1]
assert sum(MULT.values()) == sum(m + 1 for m in SUMMANDS) == 14
assert MULT[0] + MULT[1] == len(SUMMANDS) == 5

DX, DY = 0.8, 0.36
ALT = ("Dots stacked over the integers from -4 to 4. The heights are 1, 0, 3, 1, 4, 1, 3, 0, 1. The four dots over 0 "
       "and the one dot over 1 are filled in colour, and the others are hollow.")


@figure("a9-sltw-weight-diagram", size=(FULL, 1.7), alt=ALT)
def diagram(c):
    c.segment((-4.5 * DX, 0), (4.5 * DX, 0), color="muted", width=0.5)
    for w, n in MULT.items():
        c.label((w * DX, -0.24), str(w), pos="center", size="footnotesize")
        for j in range(n):
            counted = w in (0, 1)
            c.point((w * DX, (j + 0.7) * DY), color="accent" if counted else "ink", hollow=not counted, r=2.8)
