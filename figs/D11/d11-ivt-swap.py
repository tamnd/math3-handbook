"""D11, Chapter 2, fig:ivt-swap. A swap of two entries of a permutation and the inversions that it changes.

The entries 5 and 1 in the places 2 and 5 of the permutation 2 5 3 6 1 4 are swapped. Only the pairs that contain
a swapped entry and lie between the places 2 and 5 can change. The method: the program lists the inversions before
and after the swap and checks the count of the proof of the theorem: the pair of swapped entries changes by 1, the
middle entry 3 by 2 and the middle entry 6 by 0, so the total falls from 7 to 4, by an odd number.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import inversions  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

P = [2, 5, 3, 6, 1, 4]
I, J = 1, 4
Q = list(P)
Q[I], Q[J] = Q[J], Q[I]
assert Q == [2, 1, 3, 6, 5, 4]
assert inversions(P) == 7 and inversions(Q) == 4


def pair_inv(p, i, j):
    return int(p[min(i, j)] > p[max(i, j)])


CHANGE = {k: (pair_inv(Q, I, k) + pair_inv(Q, k, J)) - (pair_inv(P, I, k) + pair_inv(P, k, J)) for k in range(I + 1, J)}
assert CHANGE == {2: -2, 3: 0} and pair_inv(Q, I, J) - pair_inv(P, I, J) == -1
assert sum(CHANGE.values()) - 1 == inversions(Q) - inversions(P) == -3

S = 0.42
ALT = ("Two rows of six boxes. The top row is 2, 5, 3, 6, 1, 4 with 7 inversions; the bottom row is 2, 1, 3, 6, 5, 4 "
       "with 4 inversions. The swapped entries 5 and 1 are shaded dark and joined by a double arrow above the top row. "
       "The middle entries 3 and 6 are shaded light, with the changes minus 2 and 0 written under the bottom row, "
       "and minus 1 for the swapped pair.")


@figure("d11-ivt-swap", size=(FULL, 1.55), alt=ALT)
def swap(c):
    for r, (p, n) in enumerate(((P, inversions(P)), (Q, inversions(Q)))):
        y = -r * 0.75
        for k, v in enumerate(p):
            x = k * S
            f = tint("accent", 0.55) if k in (I, J) else (tint("accent", 0.88) if I < k < J else "white")
            c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color="ink", width=0.5, fill=f)
            c.label((x + S / 2, y + S / 2), str(v), pos="center", size="footnotesize")
        c.text((len(p) * S + 0.25, y + S / 2), f"{n} inversions", pos="right", size="footnotesize")
    c.arc(((I + J + 1) * S / 2, S), (J - I) * S / 2, 20, 160, color="accent", width=0.8, arrow="<->")
    for k, d in CHANGE.items():
        c.label((k * S + S / 2, -0.75), str(d), pos="below",
                size="footnotesize", color="accent", gap=1)
    c.label(((I + J + 1) * S / 2, -1.2), r"\text{swapped pair: } {-1}", pos="center", size="footnotesize",
            color="accent")
