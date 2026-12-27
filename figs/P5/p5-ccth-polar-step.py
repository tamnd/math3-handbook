"""P5, Chapter 9, fig:ccth-polar-step. One step of a polar code, and the two new channels.

Left: x1 = u1 + u2 and x2 = u2 enter two copies of the channel W. Right: bars from 0 to 1 whose shaded part is the
chance that the bit is lost, for z = 0.5. The program finds these chances by going through the four loss patterns.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

Z = 0.5
FIRST = SECOND = 0.0
for lost1, lost2 in product((0, 1), repeat=2):
    chance = (Z if lost1 else 1 - Z) * (Z if lost2 else 1 - Z)
    FIRST += chance * (lost1 or lost2)
    SECOND += chance * (lost1 and lost2)
assert FIRST == 0.75 == 2 * Z - Z * Z and SECOND == 0.25 == Z * Z

ALT = ("Two panels. Left: the bit u1 enters a circle with a plus sign, the bit u2 also goes up into this circle, and the "
       "result x1 enters a box W with the output y1. The bit u2 is also x2 and enters a second box W with the output "
       "y2. Right: three bars of the same length. The shaded part of the bar for the channel W is 0.5, for the bit u1 "
       "it is 0.75, and for the bit u2 it is 0.25.")


@figure("p5-ccth-polar-step", size=(FULL, 1.7), panels=2, alt=ALT)
def step(a, b):
    for y, k in ((1.2, 1), (0, 2)):
        a.rounded_rect(2.5, y - 0.35, 3.4, y + 0.35, 0.08, color="accent", fill=tint("accent", 0.85), width=0.9)
        a.label((2.95, y), "W", pos="center", size="footnotesize")
        a.label((0, y), f"u_{k}", pos="left", size="footnotesize", gap=3)
        a.arrow((3.4, y), (4.2, y), width=0.8)
        a.label((4.2, y), f"y_{k}", pos="right", size="footnotesize", gap=3)
        a.label((1.85, y), f"x_{k}", pos="above", size="footnotesize", gap=3)
    a.arrow((0, 1.2), (0.82, 1.2), width=0.8)
    a.circle((1, 1.2), 0.18, color="ink", width=0.8)
    a.segment((0.82, 1.2), (1.18, 1.2), width=0.7)
    a.segment((1, 1.02), (1, 1.38), width=0.7)
    a.arrow((1.18, 1.2), (2.5, 1.2), width=0.8)
    a.arrow((0, 0), (2.5, 0), width=0.8)
    a.arrow((1, 0), (1, 1.02), width=0.8)
    a.point((1, 0), r=1.8)
    for y, name, z in ((1.3, "W", Z), (0.6, "u_1", FIRST), (-0.1, "u_2", SECOND)):
        b.polygon([(0, y - 0.2), (3 * z, y - 0.2), (3 * z, y + 0.2), (0, y + 0.2)], fill=tint("accent", 0.45), color=None)
        b.polygon([(0, y - 0.2), (3, y - 0.2), (3, y + 0.2), (0, y + 0.2)], color="ink", width=0.8)
        b.label((0, y), name, pos="left", size="footnotesize", gap=4)
        b.label((3, y), f"{z:g}", pos="right", size="footnotesize", gap=4)
    a.caption = "one step"
    b.caption = "chance of a loss"
