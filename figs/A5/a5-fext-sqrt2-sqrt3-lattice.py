"""A5, Chapter 1, fig:fext-sqrt2-sqrt3-lattice. The five intermediate fields of Q(sqrt 2, sqrt 3)/Q as a diamond.

Q at the bottom, Q(sqrt 2), Q(sqrt 3), Q(sqrt 6) in the middle and Q(sqrt 2, sqrt 3) at the top, each edge an
inclusion of degree 2. The program checks numerically that the three middle fields differ: no a + b sqrt d with
small rational a, b equals the square root of another of 2, 3, 6.
"""

import itertools
import math

from mhb.figlib import figure

for d, e in itertools.permutations((2, 3, 6), 2):
    for a, b in itertools.product(range(-6, 7), repeat=2):
        for q in range(1, 5):
            assert abs((a + b * math.sqrt(d)) / q - math.sqrt(e)) > 1e-6

ALT = ("A diamond of five boxes. Bottom: Q. Middle row: Q of root 2, Q of root 3 and Q of root 6. Top: Q of root 2 "
       "and root 3. Each middle box is joined to the bottom and to the top by a line marked 2.")

NODES = {"Q": (0, 0), "2": (-2.0, 1.4), "3": (0, 1.4), "6": (2.0, 1.4), "T": (0, 2.8)}
NAMES = {"Q": r"\mathbb{Q}", "2": r"\mathbb{Q}(\sqrt{2})", "3": r"\mathbb{Q}(\sqrt{3})", "6": r"\mathbb{Q}(\sqrt{6})",
         "T": r"\mathbb{Q}(\sqrt{2}, \sqrt{3})"}
HALF = {"Q": 0.35, "2": 0.65, "3": 0.65, "6": 0.65, "T": 1.0}


def box(c, k):
    x, y = NODES[k]
    w = HALF[k]
    c.rounded_rect(x - w, y - 0.27, x + w, y + 0.27, 0.1, color="ink", width=0.6, fill="white")
    c.label((x, y), NAMES[k], pos="center")


@figure("a5-fext-sqrt2-sqrt3-lattice", size=(3.4, 2.4), alt=ALT)
def lattice(c):
    for m in ("2", "3", "6"):
        for lo, hi in (("Q", m), (m, "T")):
            (x0, y0), (x1, y1) = NODES[lo], NODES[hi]
            c.segment((x0, y0 + 0.27), (x1, y1 - 0.27), color="ink", width=0.6)
            side = "left" if x1 + x0 < 0 or (x0 == x1 == 0) else "right"
            c.label(((x0 + x1) / 2, (y0 + y1) / 2), "2", pos=(side if x0 == x1 else ("above " if (side == "left") == ((y1 - y0) * (x1 - x0) > 0) else "below ") + side), size="footnotesize", color="accent")
    for k in NODES:
        box(c, k)
