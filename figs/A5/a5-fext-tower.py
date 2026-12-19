"""A5, Chapter 1, fig:fext-tower. The two towers of Q(sqrt 2, cube root of 3).

Left: Q -> Q(sqrt 2) -> Q(sqrt 2, cube root 3), with the degrees 2 and 3. Right: Q -> Q(cube root 3) -> the top, with
the degrees 3 and 2. The degree 6 of the top is a multiple of 2 and of 3. The program checks that
gamma = sqrt 2 + cube root 3 is a root of the sextic x^6 - 6x^4 - 6x^3 + 12x^2 - 36x + 1 of the text, and the
formula sqrt 2 = (gamma^3 + 6 gamma - 3)/(3 gamma^2 + 2).
"""

import math

from mhb.figlib import figure

G = math.sqrt(2) + 3 ** (1 / 3)
assert abs(G ** 6 - 6 * G ** 4 - 6 * G ** 3 + 12 * G ** 2 - 36 * G + 1) < 1e-9
assert abs((G ** 3 + 6 * G - 3) / (3 * G ** 2 + 2) - math.sqrt(2)) < 1e-12

ALT = ("Four boxes. Bottom: Q. Top: Q of root 2 and the cube root of 3. On the left, lower down, Q of root 2, "
       "joined to Q by a line marked 2 and to the top by a line marked 3. On the right, Q of the cube root of 3, "
       "joined to Q by a line marked 3 and to the top by a line marked 2.")

NODES = {"Q": (0, 0), "L": (-1.9, 1.1), "R": (1.9, 1.65), "T": (0, 3.0)}
NAMES = {"Q": r"\mathbb{Q}", "L": r"\mathbb{Q}(\sqrt{2})", "R": r"\mathbb{Q}(\sqrt[3]{3})",
         "T": r"\mathbb{Q}(\sqrt{2}, \sqrt[3]{3})"}
HALF = {"Q": 0.35, "L": 0.62, "R": 0.75, "T": 1.0}


@figure("a5-fext-tower", size=(3.6, 2.5), alt=ALT)
def tower(c):
    for lo, hi, deg, side in (("Q", "L", 2, "left"), ("L", "T", 3, "left"), ("Q", "R", 3, "right"),
                              ("R", "T", 2, "right")):
        (x0, y0), (x1, y1) = NODES[lo], NODES[hi]
        c.segment((x0, y0 + 0.27), (x1, y1 - 0.27), color="ink", width=0.6)
        c.label(((x0 + x1) / 2, (y0 + y1) / 2), str(deg), pos=(side if x0 == x1 else ("above " if (side == "left") == ((y1 - y0) * (x1 - x0) > 0) else "below ") + side), color="accent", size="footnotesize")
    for k, (x, y) in NODES.items():
        w = HALF[k]
        c.rounded_rect(x - w, y - 0.27, x + w, y + 0.27, 0.1, color="ink", width=0.6, fill="white")
        c.label((x, y), NAMES[k], pos="center")
