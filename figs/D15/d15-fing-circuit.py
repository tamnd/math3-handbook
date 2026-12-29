"""D15, Chapter 4, fig:fing-circuit. The circuit of size 6 for (x^2 - y^2)^2 and its values at (3, 5) modulo 11.

The gates are g1 = x, g2 = y, g3 = g1 + g2, g4 = g1 - g2, g5 = g3 * g4 and g6 = g5 * g5. The program evaluates them
modulo 11 at (3, 5), checks the values 3, 5, 8, 9, 6, 3 of ex:fing-circuit-eleven, and checks that g6 equals
(x^2 - y^2)^2 at this point.
"""

from mhb.figlib import FULL, figure, style

Q = 11
x, y = 3, 5
g = [x % Q, y % Q]
g.append((g[0] + g[1]) % Q)
g.append((g[0] - g[1]) % Q)
g.append(g[2] * g[3] % Q)
g.append(g[4] * g[4] % Q)
assert g == [3, 5, 8, 9, 6, 3]
assert g[5] == (x * x - y * y) ** 2 % Q

OPS = ["x", "y", "+", "-", r"\times", r"\times"]
POS = [(0.0, 0.0), (3.0, 0.0), (0.0, 1.3), (3.0, 1.3), (1.5, 2.6), (1.5, 3.9)]
WIRES = [(0, 2), (1, 2), (0, 3), (1, 3), (2, 4), (3, 4)]

ALT = ("A circuit drawn from bottom to top. At the bottom are the inputs x and y. Each feeds a plus gate on the left "
       "and a minus gate on the right. These two feed a times gate in the middle, and a second times gate at the top "
       "takes the middle gate twice, by two curved wires. Each gate shows its operation, and next to it its value "
       "modulo 11 at x = 3 and y = 5: 3 for x, 5 for y, 8 for the plus gate, 9 for the minus gate, 6 for the middle "
       "product and 3 for the top.")


@figure("d15-fing-circuit", size=(FULL, 2.6), aspect="equal", alt=ALT)
def draw(c):
    for a, b in WIRES:
        (xa, ya), (xb, yb) = POS[a], POS[b]
        c.arrow((xa, ya + 0.3), (xb, yb - 0.3), color="muted", width=style.CTRL)
    (xa, ya), (xb, yb) = POS[4], POS[5]
    c.path([(xa - 0.2, ya + 0.3), (xa - 0.45, (ya + yb) / 2), (xb - 0.2, yb - 0.3)], color="muted",
           width=style.CTRL, smooth=True, arrow="->")
    c.path([(xa + 0.2, ya + 0.3), (xa + 0.45, (ya + yb) / 2), (xb + 0.2, yb - 0.3)], color="muted",
           width=style.CTRL, smooth=True, arrow="->")
    for k, (px, py) in enumerate(POS):
        c.circle((px, py), 0.3, color="ink", width=style.VECTOR)
        c.label((px, py), OPS[k], pos="center", size="footnotesize")
        c.label((px + 0.35, py - 0.1), str(g[k]), pos="right", size="scriptsize", color="series1")
        c.label((px - 0.35, py), f"g_{k + 1}", pos="left", size="scriptsize", color="muted")
