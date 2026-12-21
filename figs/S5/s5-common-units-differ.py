"""S5, Chapter 6, fig:common-units-differ. Two strips of the same length: (top) cut into halves with one half shaded,
(bottom) cut into thirds with one third hatched. The cuts of the two strips do not line up, so a half and a third are
parts of different sizes.

Method: the cuts are at k/2 and k/3 of the length; the program checks that no cut inside the strip is shared.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

L, H = 6.0, 0.7
assert {F(k, 2) for k in range(1, 2)} & {F(k, 3) for k in range(1, 3)} == set()


@figure("s5-common-units-differ", size=(WIDE, 1.4), alt="Two strips of the same length. The top strip is cut into two halves with one half shaded. The bottom strip is cut into three thirds with one third hatched. The cuts of the two strips are in different places.")
def units_differ(c):
    kid(c)
    strip(c, 2, 1, at=(0, 0), length=L, h=H, labels=[fr(1, 2), None])
    n0 = len(c.items)
    strip(c, 3, 0, at=(0, -1.0), length=L, h=H, hatched={0}, labels=[fr(1, 3), None, None])
    # The label 1/3 sits on the hatching: a halo keeps the hatch lines off the fraction.
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True
