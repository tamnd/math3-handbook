"""S10, Chapter 3, fig:iad-moves. Four sums as moves on the number line: (a) 2 + 3 = 5, (b) 2 + (-5) = -3,
(c) -3 + 5 = 2, (d) -1 + (-4) = -5. A move to the right is solid, a move to the left is dashed."""

from mhb.figlib import FULL, figure
from _s10 import dot, move, signed_line
from s10kit_iad import tag

U = 0.36
SUMS = [(2, 3), (2, -5), (-3, 5), (-1, -4)]
GAP = 1.05


@figure("s10-iad-moves", size=(FULL, 3.6), alt="Four number lines from -7 to 7. On each, an arrow goes from the first number of a sum to the sum: 2 to 5 marked +3, 2 to -3 marked -5, -3 to 2 marked +5, and -1 to -5 marked -4.")
def moves(c):
    for i, (a, b) in enumerate(SUMS):
        y = -i * GAP
        X = signed_line(c, -7, 7, unit=U, y=y)
        end = move(c, X, a, b, y=y, rise=0.42)
        assert end == a + b
        dot(c, X, a, y=y, r=2.2)
        dot(c, X, end, y=y, r=2.2, hollow=True)
        sb = f"({b})" if b < 0 else f"{b}"
        tag(c, (X(-7) - 0.45, y + 0.2), f"({'abcd'[i]}) ${a} + {sb} = {end}$", size="footnotesize")
