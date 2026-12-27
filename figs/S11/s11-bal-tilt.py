"""S11, Chapter 5, fig:bal-tilt. The balance of 2x + 3 against 9 for (a) x = 2 and (b) x = 4. The left pan weighs
2x + 3, computed here (7 and 11); balance_eq tilts the beam toward the heavier pan, and the caption compares the
two weights with < or >."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bal import *

from mhb.figlib import figure  # noqa: E402

A, B, C, D = 2, 3, 0, 9


ALT = ("Two balances, each with 2 boxes x and 3 squares on the left pan and 9 squares on the right pan. Left, (a), "
       "for x equal to 2: the right pan hangs lower, 7 is less than 9. Right, (b), for x equal to 4: the left pan "
       "hangs lower, 11 is greater than 9.")


@figure("s11-bal-tilt", alt=ALT)
def tikz(_canvas) -> str:
    items = []
    for x in (2, 4):
        left, right = A * x + B, C * x + D
        assert left != right
        code, w = scale_panel(A, B, C, D, value=x)
        rel = "<" if left < right else ">"
        items.append((code, w, f"$x = {x}$: ${left} {rel} {right}$"))
    assert [i[2] for i in items] == ["$x = 2$: $7 < 9$", "$x = 4$: $11 > 9$"]
    return panels(items, gap=1.0, ycap=-0.2)
