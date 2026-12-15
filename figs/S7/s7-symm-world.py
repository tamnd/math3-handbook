"""S7, Chapter 4, fig:symm-world. Symmetry in nature. (a) A leaf with one line of symmetry along its middle vein.
(b) A flower with five petals: 5 lines of symmetry and turn symmetry of order 5. (c) A snowflake: 6 lines of
symmetry and turn symmetry of order 6.

Method: the leaf is a curve and its mirror image in the vein (reflect()); the flower is one petal and its turns by
72 degrees; the snowflake is one arm, made symmetric in its own line, and its turns by 60 degrees. The asserts
check that each line drawn sends the shape onto itself.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import LIGHT, SHADE, kid, mirror, polar, reflect, rotate, same_set  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

LEAF_HALF = [(0.0, -1.1 + 2.2 * t / 40) for t in range(41)]
LEAF_HALF = [(0.55 * math.sin(math.pi * (y + 1.1) / 2.2) ** 1.3, y) for _, y in LEAF_HALF]
LEAF = LEAF_HALF + [reflect(p, (0, 0), (0, 1)) for p in LEAF_HALF[::-1]]
assert same_set([reflect(p, (0, 0), (0, 1)) for p in LEAF], LEAF)

O2 = (3.2, 0.0)
PETAL = [polar(O2, 1.0 * math.sin(math.pi * k / 30) ** 0.7, 90 - 32 + 64 * k / 30) for k in range(31)]
FLOWER = [p for k in range(5) for p in (rotate(q, O2, 72 * k) for q in PETAL)]
for k in range(5):
    assert same_set([reflect(p, O2, polar(O2, 1, 90 + 36 * k)) for p in FLOWER], FLOWER)
assert same_set([rotate(p, O2, 72) for p in FLOWER], FLOWER)

O3 = (6.4, 0.0)
ARM = [((O3[0], O3[1]), (O3[0], O3[1] + 1.05))]
for y, s in ((0.45, 0.3), (0.75, 0.22)):          # side twigs, each with its mirror twig
    base = (O3[0], O3[1] + y)
    tip = (base[0] + s, base[1] + s)
    ARM += [(base, tip), (base, reflect(tip, O3, (O3[0], O3[1] + 1)))]
FLAKE = [tuple(rotate(p, O3, 60 * k) for p in seg) for k in range(6) for seg in ARM]
ENDS = [p for seg in FLAKE for p in seg]
for k in range(6):
    assert same_set([reflect(p, O3, polar(O3, 1, 90 + 30 * k)) for p in ENDS], ENDS)


@figure("s7-symm-world", size=(FULL, 1.75), alt="A leaf with a line of symmetry along its vein; a flower with five petals and five lines of symmetry; a snowflake with six arms and six lines of symmetry.")
def symm_world(c):
    kid(c, "normalsize")
    c.polygon(LEAF, fill=LIGHT, width=0.9)
    c.segment((0, -1.35), (0, -1.1), color="ink", width=1.2)
    mirror(c, (0, -1.25), (0, 1.3), width=1.0)
    c.text((0, -1.75), "(a) a leaf: 1 line", size="normalsize")
    for k in range(5):
        c.polygon([rotate(q, O2, 72 * k) for q in PETAL], fill=SHADE if k == 0 else LIGHT, width=0.8)
    for k in range(5):
        mirror(c, polar(O2, 1.2, 90 + 36 * k), polar(O2, 1.2, 270 + 36 * k), width=0.7)
    c.circle(O2, 0.16, fill="white", width=0.8)
    c.text((O2[0], -1.75), "(b) a flower: 5 lines", size="normalsize")
    for p, q in FLAKE:
        c.segment(p, q, color="ink", width=1.4)
    for k in range(6):
        mirror(c, polar(O3, 1.3, 90 + 30 * k), polar(O3, 1.3, 270 + 30 * k), width=0.7)
    c.text((O3[0], -1.75), "(c) a snowflake: 6 lines", size="normalsize")
