"""T5, Chapter 2, fig:lcmp-units. The annuli of K^x for q = 5 and the classes of units modulo pi and pi^2.

The program checks the classes for Q_5: four classes of units modulo 5, and five classes modulo 25 over the class of 1.
"""

from math import cos, hypot, pi, sin

from mhb.figlib import FULL, figure, tint

UNITS = [a for a in range(5) if a]
OVER_ONE = [a for a in range(25) if a % 5 == 1]
assert UNITS == [1, 2, 3, 4] and OVER_ONE == [1, 6, 11, 16, 21]
RADII = {2: 0.36, 1: 0.66, 0: 0.96, -1: 1.26}
C = 3.35
BIG, SMALL = 0.40, 0.118
CENTER = {a: (C + 0.70 * cos(pi / 2 - pi / 2 * j), 0.70 * sin(pi / 2 - pi / 2 * j)) for j, a in enumerate(UNITS)}
SUB = {a: (CENTER[1][0] + 0.25 * cos(pi / 2 - 2 * pi * j / 5), CENTER[1][1] + 0.25 * sin(pi / 2 - 2 * pi * j / 5))
       for j, a in enumerate(OVER_ONE)}
assert all(hypot(SUB[a][0] - SUB[b][0], SUB[a][1] - SUB[b][1]) > 2 * SMALL for a in SUB for b in SUB if a < b)
assert all(hypot(CENTER[a][0] - CENTER[b][0], CENTER[a][1] - CENTER[b][1]) > 2 * BIG for a in UNITS for b in UNITS
           if a < b)

ALT = ("Left, four annuli around the point 0 with the labels -1, 0, 1, 2 from the outside to the inside. The annulus "
       "with the label 0 has the darkest shade. Right, this annulus with four discs, the classes 1, 2, 3, 4. In the "
       "disc of the class 1 are five smaller discs with the numbers 1, 6, 11, 16, 21.")


@figure("t5-lcmp-units", size=(FULL, 2.55), aspect="equal", alt=ALT)
def plot(c):
    c.view(-1.5, 4.75, -1.62, 1.35)
    c.circle((0, 0), RADII[-1], color="ink", width=0.7, fill=tint("accent", 0.93))
    c.circle((0, 0), RADII[0], color="ink", width=0.7, fill=tint("accent", 0.6))
    c.circle((0, 0), RADII[1], color="ink", width=0.7, fill=tint("accent", 0.93))
    c.circle((0, 0), RADII[2], color="ink", width=0.7, fill=tint("accent", 0.93))
    c.circle((0, 0), 0.13, color="muted", width=0.5, dash="dashed", fill="white")
    c.point((0, 0), r=1.4)
    for v, r in RADII.items():
        c.label((0, r - 0.15 if v < 2 else r - 0.12), str(v), pos="center", size="footnotesize", gap=0)
    c.circle((C, 0), 1.18, color="ink", width=0.7, fill=tint("accent", 0.88))
    c.circle((C, 0), 0.22, color="ink", width=0.7, fill="white")
    for a in UNITS:
        c.circle(CENTER[a], BIG, color="accent", width=0.9, fill=tint("accent", 0.75) if a == 1 else "white")
        if a != 1:
            c.label(CENTER[a], str(a), pos="center", size="small", gap=0)
    for a, p in SUB.items():
        c.circle(p, SMALL, color="accent", width=0.6, fill="white")
        c.label(p, str(a), pos="center", size="tiny", gap=0)
    c.text((0, -1.48), r"(a) $K^\times$", size="footnotesize", gap=0)
    c.text((C, -1.48), r"(b) $U_K$", size="footnotesize", gap=0)
