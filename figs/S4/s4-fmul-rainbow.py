"""S4, Chapter 8, fig:s4-fmul-rainbow. The factors of 36 in a row, smallest first, with an arc over each factor pair:
1 and 36, 2 and 18, 3 and 12, 4 and 9. The 6 in the middle pairs with itself, because 6 x 6 = 36.

Method: the factors and pairs come from the kit; the code checks that the factors are 1, 2, 3, 4, 6, 9, 12, 18 and
36 and that the arcs join the k-th factor from the left with the k-th from the right.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_fmul import FILL, factors, pairs  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N = 36
F = factors(N)
assert F == [1, 2, 3, 4, 6, 9, 12, 18, 36]
P = pairs(N)
assert all((F[k], F[-1 - k]) == P[k] for k in range(len(P)))
GAP = 0.62


@figure("s4-fmul-rainbow", size=(WIDE, 1.9), alt="The numbers 1, 2, 3, 4, 6, 9, 12, 18 and 36 in a row. Arcs join 1 and 36, 2 and 18, 3 and 12, and 4 and 9, one inside the other, like a rainbow. The 6 in the middle has a shaded circle round it.")
def rainbow(c):
    kid(c)
    xs = {f: k * GAP for k, f in enumerate(F)}
    for f, x in xs.items():
        c.label((x, 0), str(f), pos="center", size="large")
    for k, (a, b) in enumerate(P):
        if a == b:
            continue
        x0, x1 = xs[a], xs[b]
        m, r = (x0 + x1) / 2, (x1 - x0) / 2
        t = np.linspace(np.pi, 0, 60)
        c.path([(m + r * np.cos(s), 0.25 + 0.4 * r * np.sin(s)) for s in t], color="accent", width=1.4)
    c.circle((xs[6], 0), 0.24, color="ink", width=0.8, fill=FILL)
    c.label((xs[6], 0), "6", pos="center", size="large")
