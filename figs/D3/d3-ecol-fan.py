"""D3, Chapter 6, fig:ecol-fan. A Vizing fan v0, v1, v2 at the vertex u, with the free colors of each vertex.

The edge uv0 has no color yet. The colors are 1 to 4, one more than the largest degree 3. The free colors are in
braces. The method: the program checks that the partial coloring is proper, computes the free colors, and builds the
fan as the Misra-Gries algorithm does: from v0, add a neighbour w of u when the color of uw is free at the last vertex
added. It checks that the fan is v0, v1, v2 and that it cannot grow.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import draw_fan, free_colors, proper_edge  # noqa: E402

from mhb.figlib import figure  # noqa: E402

COL = {("u", "v1"): 1, ("u", "v2"): 2, ("v0", "a0"): 2, ("v0", "b0"): 3, ("v1", "y"): 3, ("v1", "a1"): 4,
       ("v2", "a2"): 3, ("v2", "b2"): 4, ("y", "z"): 1}
assert proper_edge(COL)
FAN = ["v0"]
while True:
    w = [e[1] for e, x in COL.items() if e[0] == "u" and x in free_colors(COL, FAN[-1]) and e[1] not in FAN]
    if not w:
        break
    FAN.append(w[0])
assert FAN == ["v0", "v1", "v2"]
assert free_colors(COL, "u") == [3, 4] and free_colors(COL, "v2") == [1]

ALT = ("A dot u at the bottom with edges up to v1 and v2 in the first and second colors, and a dashed grey edge to "
       "v0 on the left. Short stubs in other colors leave v0, v1 and v2. Small braces give the free colors: 3 and 4 "
       "at u, 1 and 4 at v0, 2 at v1, 1 at v2. A path from v1 goes up to y and on to z.")


@figure("d3-ecol-fan", size=(2.9, 2.0), alt=ALT)
def fan(c):
    draw_fan(c, COL, thick={("u", "v1"), ("u", "v2")})
