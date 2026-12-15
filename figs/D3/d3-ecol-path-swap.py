"""D3, Chapter 6, fig:ecol-path-swap. The path swap of the Misra-Gries step, for the fan of fig:ecol-fan.

Color c = 3 is free at u, and color d = 1 is free at v2, the last vertex of the fan. Color 1 is not free at u, so
the step swaps the colors 1 and 3 on the path from u that starts with color 1, here u v1 y z. After the swap, color 1
is free at u and at v0, and uv0 gets color 1. The method: the program finds the path, swaps the colors, checks that
the shorter fan v0 ends at a vertex with color 1 free, and checks that the final coloring is proper.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import draw_fan, free_colors, key, proper_edge  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

BEFORE = {("u", "v1"): 1, ("u", "v2"): 2, ("v0", "a0"): 2, ("v0", "b0"): 3, ("v1", "y"): 3, ("v1", "a1"): 4,
          ("v2", "a2"): 3, ("v2", "b2"): 4, ("y", "z"): 1}
assert proper_edge(BEFORE)
C, D = free_colors(BEFORE, "u")[0], free_colors(BEFORE, "v2")[0]
assert (C, D) == (3, 1)
PATH, x = ["u"], D
while nxt := [w for e, y in BEFORE.items() if y == x and PATH[-1] in e for w in e if w != PATH[-1]]:
    PATH, x = PATH + nxt, C + D - x
assert PATH == ["u", "v1", "y", "z"]
PE = {key((PATH[i], PATH[i + 1])) for i in range(len(PATH) - 1)}
SWAP = {e: (C + D - x if key(e) in PE else x) for e, x in BEFORE.items()}
assert proper_edge(SWAP) and D in free_colors(SWAP, "u") and D in free_colors(SWAP, "v0")
assert SWAP[("u", "v1")] not in free_colors(SWAP, "v0")  # v0, v1 is no longer a fan, so the fan stops at v0
FINAL = SWAP | {("u", "v0"): D}
assert proper_edge(FINAL)
THICK = {e for e in BEFORE if key(e) in PE}

ALT = ("Two panels with the fan of u. (a) The path from u to v1, y and z in the first and third colors, drawn thick; "
       "uv0 is dashed grey. (b) The two colors are swapped on the path, and uv0 has the first color; the free colors "
       "in braces are updated.")


@figure("d3-ecol-path-swap", size=(WIDE, 1.9), panels=2, alt=ALT)
def path_swap(a, b):
    draw_fan(a, BEFORE, thick=THICK)
    draw_fan(b, FINAL, thick=THICK | {("u", "v0")})
    a.caption = "the path in colors $d = 1$ and $c = 3$"
    b.caption = "after the swap, $uv_0$ gets color 1"
