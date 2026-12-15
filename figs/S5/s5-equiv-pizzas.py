"""S5, Chapter 3, fig:equiv-pizzas. Three pizzas of the same size: one in 2 slices with 1 shaded, one in 4 slices with 2
shaded, one in 8 slices with 4 shaded. The shaded part is the same half each time.

Method: pizza i has 2^(i+1) slices and half of them shaded, from the same starting edge; the program checks 1/2 = 2/4 = 4/8.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, pie  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CUTS = [(2, 1), (4, 2), (8, 4)]
assert len({F(k, n) for n, k in CUTS}) == 1
R, STEP = 1.05, 3.2


@figure("s5-equiv-pizzas", size=(FULL, 2.6), alt="Three round pizzas of the same size. The first has 2 slices with 1 shaded, the second has 4 slices with 2 shaded, and the third has 8 slices with 4 shaded. The shaded half is the same in all three.")
def pizzas(c):
    kid(c)
    for i, (n, k) in enumerate(CUTS):
        x = i * STEP
        pie(c, n, k, at=(x, 0), r=R)
        c.label((x, -R - 0.2), fr(k, n), pos="below")
