"""F8, Chapter 10, fig:morr-degree. A set of rank alpha and degree 3 with a curve of smaller rank in its second part.

The set is a rectangle of width 6 that two segments cut into three parts. The program checks that the parts cover the
rectangle without overlap, and that the curve Y stays in the interior of the second part.
"""

from math import sin, pi

from mhb.figlib import FULL, figure, tint

CUTS = [0.0, 1.9, 4.2, 6.0]
H = 2.0
assert abs(sum((b - a) * H for a, b in zip(CUTS, CUTS[1:])) - 6.0 * H) < 1e-12
assert all(a < b for a, b in zip(CUTS, CUTS[1:])) and len(CUTS) - 1 == 3
Y = [(3.05 + 0.28 * sin(2 * pi * t / 60), 0.18 + (H - 0.36) * t / 60) for t in range(61)]
assert all(CUTS[1] < x < CUTS[2] and 0 < y < H for x, y in Y)

ALT = ("A rectangle X that two vertical lines cut into three shaded parts X1, X2 and X3. In the middle part a thin "
       "wavy curve, named Y, runs from near the bottom to near the top.")


@figure("f8-morr-degree", size=(FULL * 0.72, 1.7), alt=ALT)
def degree(c):
    for k, (a, b) in enumerate(zip(CUTS, CUTS[1:])):
        c.polygon([(a, 0), (b, 0), (b, H), (a, H)], fill=tint("accent", (0.88, 0.76, 0.88)[k]), color="ink",
                  width=0.8)
    c.label((0.95, H / 2), "X_1", pos="center")
    c.label((2.4, H / 2), "X_2", pos="center")
    c.label((5.1, H / 2), "X_3", pos="center")
    c.curve(Y, color="accent", width=1.3)
    c.label((2.95, 1.55), "Y", pos="right", color="accent")
    c.brace((0, H + 0.12), (6.0, H + 0.12), "X")
