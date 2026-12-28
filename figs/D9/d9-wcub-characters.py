"""D9, Chapter 1, fig:wcub-characters. The eight characters chi_S on {-1, 1}^3, one small cube for each set S, with the
filled corners at the value -1. Checked: each chi_S with S nonempty has four corners with the value -1, and two different
characters agree at exactly four corners."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from itertools import combinations, product  # noqa: E402
from math import prod  # noqa: E402

CORNERS = list(product((1, -1), repeat=3))
SETS = [S for k in range(4) for S in combinations((1, 2, 3), k)]


def chi(S, x):
    return prod(x[i - 1] for i in S)


assert len(SETS) == 8
for S in SETS[1:]:
    assert sum(chi(S, x) == -1 for x in CORNERS) == 4
for S, T in combinations(SETS, 2):
    assert sum(chi(S, x) == chi(T, x) for x in CORNERS) == 4

ALT = ("Eight small cubes in two rows of four, each with a dot at each corner and a name below it. The first cube has "
       "only hollow dots. Each of the other seven has four filled dots and four hollow dots, in a different pattern.")


def at(x):
    """The corner (1, 1, 1) is at the lower left in front; x_1 runs to the right, x_2 to the back, x_3 up."""
    a, b, c = ((1 - t) / 2 for t in x)
    return (2.0 * a + 0.9 * b, 2.0 * c + 0.7 * b)


HIDDEN = (1, -1, 1)
EDGES = [(u, v) for u in CORNERS for v in CORNERS if u < v and sum(p != q for p, q in zip(u, v)) == 1]


def name(S):
    return r"\chi_{\emptyset}" if not S else r"\chi_{\{" + ", ".join(map(str, S)) + r"\}}"


@figure("d9-wcub-characters", size=(FULL, 3.2), panels=8, cols=4, aspect="equal", alt=ALT)
def draw(*cs):
    for c, S in zip(cs, SETS):
        for u, v in EDGES:
            back = HIDDEN in (u, v)
            c.segment(at(u), at(v), color="muted" if back else "ink", width=style.CTRL,
                      dash="dashed" if back else "solid")
        for x in CORNERS:
            c.point(at(x), hollow=chi(S, x) == 1, r=2.4)
        c.label((1.45, -0.25), name(S), pos="below", size="footnotesize")
