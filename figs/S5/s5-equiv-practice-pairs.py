"""S5, Chapter 3, fig:equiv-practice-pairs. Four pairs of strips of the same length, (a) to (d). In (a) and (b) the
shaded parts are the same amount (1/3 = 2/6, 2/5 = 4/10); in (c) and (d) they are not (3/4 and 5/8, 2/3 and 3/4).

Method: each pair is (k1/n1, k2/n2); the program checks which pairs are equal.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PAIRS = [((1, 3), (2, 6)), ((2, 5), (4, 10)), ((3, 4), (5, 8)), ((2, 3), (3, 4))]
SAME = [F(*p) == F(*q) for p, q in PAIRS]
assert SAME == [True, True, False, False]
L, H = 4.4, 0.55


@figure("s5-equiv-practice-pairs", size=(FULL, 2.6), panels=4, cols=2, share=True, alt="Four pairs of strips of the same length. (a) 1 of 3 parts shaded over 2 of 6 parts shaded. (b) 2 of 5 over 4 of 10. (c) 3 of 4 over 5 of 8. (d) 2 of 3 over 3 of 4.")
def practice_pairs(*ps):
    for p, ((k1, n1), (k2, n2)) in zip(ps, PAIRS, strict=True):
        kid(p)
        strip(p, n1, shade=k1, at=(0, H + 0.25), length=L, h=H)
        strip(p, n2, shade=k2, at=(0, 0), length=L, h=H)
        p.caption = ""
