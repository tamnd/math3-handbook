"""A5, Chapter 1, fig:fext-cbrt2-tower. Two towers from Q to Q(cube root of 2, omega).

Left: Q -> Q(cube root 2) -> Q(cube root 2, omega), with the degrees 3 and 2. Right: Q -> Q(omega) -> the top, with
the degrees 2 and 3. Both products are 6. The program checks the degrees that the figure shows: 3 * 2 = 2 * 3 = 6,
and that omega is not real, the reason for the degree 2 on the left.
"""

import cmath
import math

from mhb.figlib import figure

W = cmath.exp(2j * math.pi / 3)
assert abs(W.imag) > 0.5 and abs(W * W + W + 1) < 1e-12
STEPS = {"left": (3, 2), "right": (2, 3)}
assert all(p * q == 6 for p, q in STEPS.values())

ALT = ("Four boxes. Bottom: Q. Top: Q of the cube root of 2 and omega. On the left, Q of the cube root of 2, joined "
       "to Q by a line marked 3 and to the top by a line marked 2. On the right, lower down, Q of omega, joined to Q "
       "by a line marked 2 and to the top by a line marked 3.")

NODES = {"Q": (0, 0), "L": (-1.9, 1.65), "R": (1.9, 1.1), "T": (0, 3.0)}
NAMES = {"Q": r"\mathbb{Q}", "L": r"\mathbb{Q}(\sqrt[3]{2})", "R": r"\mathbb{Q}(\omega)",
         "T": r"\mathbb{Q}(\sqrt[3]{2}, \omega)"}
HALF = {"Q": 0.35, "L": 0.75, "R": 0.6, "T": 1.0}


@figure("a5-fext-cbrt2-tower", size=(3.6, 2.5), alt=ALT)
def tower(c):
    for lo, hi, deg, side in (("Q", "L", 3, "left"), ("L", "T", 2, "left"), ("Q", "R", 2, "right"),
                              ("R", "T", 3, "right")):
        (x0, y0), (x1, y1) = NODES[lo], NODES[hi]
        c.segment((x0, y0 + 0.27), (x1, y1 - 0.27), color="ink", width=0.6)
        c.label(((x0 + x1) / 2, (y0 + y1) / 2), str(deg), pos=(side if x0 == x1 else ("above " if (side == "left") == ((y1 - y0) * (x1 - x0) > 0) else "below ") + side), color="accent", size="footnotesize")
    for k, (x, y) in NODES.items():
        w = HALF[k]
        c.rounded_rect(x - w, y - 0.27, x + w, y + 0.27, 0.1, color="ink", width=0.6, fill="white")
        c.label((x, y), NAMES[k], pos="center")
