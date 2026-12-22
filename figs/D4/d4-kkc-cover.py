"""D4, Chapter 12, fig:kkc-cover. The up-set of the subsets of a 3 by 3 grid that meet every row, a minimal element,
and the cover by the three points of the first row.

The method: the program lists the 27 minimal elements (one point in each row), checks that each member of the up-set
contains one of them by a pass over all 512 subsets, and checks that the three singletons of the first row form a
cover. With exact fractions it checks the costs in the caption: 3p = 1/2 at p = 1/6, and 27 p^3 = 1/2 at
p = 54^(-1/3), which lies in (0.2645, 0.2646).
"""

import itertools
from fractions import Fraction

from mhb.figlib import FULL, figure

N = 3
POINTS = [(r, c) for r in range(N) for c in range(N)]
MINIMAL = [frozenset(enumerate(cols)) for cols in itertools.product(range(N), repeat=N)]
assert len(MINIMAL) == 27
COVER = [frozenset({(0, c)}) for c in range(N)]
for mask in range(1 << 9):
    s = frozenset(POINTS[i] for i in range(9) if mask >> i & 1)
    member = all(any((r, c) in s for c in range(N)) for r in range(N))
    assert member == any(m <= s for m in MINIMAL)
    if member:
        assert any(t <= s for t in COVER)
assert 3 * Fraction(1, 6) == Fraction(1, 2)
assert 27 * Fraction(2645, 10000) ** 3 < Fraction(1, 2) < 27 * Fraction(2646, 10000) ** 3

S = [(0, 2), (1, 0), (2, 1)]  # a minimal element: one point in each row
assert frozenset(S) in MINIMAL
GAP = 4.2


def at(r, c, shift=0.0):
    return (c + shift, N - 1 - r)


ALT = ("Two copies of a 3 by 3 grid of dots, each row in a light box. In the left copy three dots are marked, one in "
       "each row: a minimal element. In the right copy the three dots of the top row are marked: the cover by the "
       "three singletons of the first row.")


@figure("d4-kkc-cover", size=(FULL, 1.9), alt=ALT)
def cover(c):
    for shift in (0.0, GAP):
        for r in range(N):
            x0, y = at(r, 0, shift)
            c.rounded_rect(x0 - 0.35, y - 0.3, x0 + N - 1 + 0.35, y + 0.3, 0.25, color="light", width=0.6)
        for r, col in POINTS:
            c.point(at(r, col, shift), r=1.6, color="muted")
    for r, col in S:
        c.point(at(r, col), r=2.6, color="accent")
    for t in COVER:
        (r, col), = t
        c.point(at(r, col, GAP), r=2.6, color="accent")
        c.circle(at(r, col, GAP), 0.2, color="accent", width=0.8)
