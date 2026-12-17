"""A5, Chapter 4, fig:sepn-primitive-lattice. The fields of Q(sqrt 2, sqrt 3) and the minimal polynomials of gamma.

gamma = sqrt 2 + sqrt 3. Its minimal polynomial over each intermediate field E is: over Q, x^4 - 10x^2 + 1; over
Q(sqrt 2), x^2 - 2 sqrt 2 x - 1; over Q(sqrt 3), x^2 - 2 sqrt 3 x + 1; over Q(sqrt 6), x^2 - (5 + 2 sqrt 6); over
L = Q(sqrt 2, sqrt 3), x - gamma. The program checks that gamma is a root of each, and that each quadratic divides
the quartic, by multiplying it with its conjugate.
"""

import math

from mhb.figlib import figure

S2, S3, S6 = math.sqrt(2), math.sqrt(3), math.sqrt(6)
G = S2 + S3
assert abs(G ** 4 - 10 * G ** 2 + 1) < 1e-10
assert abs(G ** 2 - 2 * S2 * G - 1) < 1e-12
assert abs(G ** 2 - 2 * S3 * G + 1) < 1e-12
assert abs(G ** 2 - (5 + 2 * S6)) < 1e-12
# (x^2 - 2r x + s)(x^2 + 2r x + s) = x^4 + (2s - 4r^2) x^2 + s^2 = x^4 - 10x^2 + 1 for (r^2, s) = (2, -1), (3, 1)
assert (2 * -1 - 4 * 2, (-1) ** 2) == (-10, 1) and (2 * 1 - 4 * 3, 1 ** 2) == (-10, 1)
# (x^2 - 5 - 2 sqrt 6)(x^2 - 5 + 2 sqrt 6) = (x^2 - 5)^2 - 24 = x^4 - 10x^2 + 1
assert 25 - 24 == 1

ALT = ("A diamond of five boxes. Bottom: Q, with x to the fourth minus 10 x squared plus 1. Middle row: Q of root 2 "
       "with x squared minus 2 root 2 x minus 1, Q of root 3 with x squared minus 2 root 3 x plus 1, and Q of root "
       "6 with x squared minus (5 plus 2 root 6). Top: L, the field Q of root 2 and root 3, with x minus gamma. "
       "Each box holds a field and the minimal polynomial of gamma, root 2 plus root 3, over it.")

NODES = {"Q": (0, 0), "2": (-2.3, 1.45), "3": (0, 1.45), "6": (2.3, 1.45), "T": (0, 2.9)}
NAMES = {"Q": r"\mathbb{Q}", "2": r"\mathbb{Q}(\sqrt{2})", "3": r"\mathbb{Q}(\sqrt{3})", "6": r"\mathbb{Q}(\sqrt{6})",
         "T": r"L = \mathbb{Q}(\sqrt{2}, \sqrt{3})"}
POLY = {"Q": r"x^4 - 10x^2 + 1", "2": r"x^2 - 2\sqrt{2}\,x - 1", "3": r"x^2 - 2\sqrt{3}\,x + 1",
        "6": r"x^2 - (5 + 2\sqrt{6})", "T": r"x - \gamma"}
HALF = {"Q": 0.85, "2": 1.0, "3": 1.0, "6": 1.0, "T": 1.05}
H = 0.36


@figure("a5-sepn-primitive-lattice", size=(5.3, 2.7), alt=ALT)
def lattice(c):
    for m in ("2", "3", "6"):
        for lo, hi in (("Q", m), (m, "T")):
            (x0, y0), (x1, y1) = NODES[lo], NODES[hi]
            c.segment((x0, y0 + H), (x1, y1 - H), color="ink", width=0.6)
    for k, (x, y) in NODES.items():
        w = HALF[k]
        c.rounded_rect(x - w, y - H, x + w, y + H, 0.1, color="ink", width=0.6, fill="white")
        c.label((x, y + 0.14), NAMES[k], pos="center")
        c.label((x, y - 0.17), POLY[k], pos="center", size="footnotesize", color="accent")
