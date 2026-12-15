"""S7, Chapter 8, fig:circum-arcs. Three ways from A to B, 8 cm apart. (a) One semicircle on AB. (b) Two semicircles,
each on 4 cm. (c) Four semicircles, each on 2 cm. Each way is 12.56 cm long, the same length.

Method: drawing units are centimetres; the semicircles alternate above and below the line. The asserts check that
each drawn way is pi x 8 / 2 long, and that 3.14 x 8 / 2 = 12.56.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import PI, circ, kid, length  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

AB = 8.0


def way(n):
    """n semicircles on equal parts of AB, the first above the line."""
    d = AB / n
    pts = []
    for k in range(n):
        cx = d * k + d / 2
        arc = circ((cx, 0), d / 2, 180, 0, n=120) if k % 2 == 0 else circ((cx, 0), d / 2, 180, 360, n=120)
        pts += arc if not pts else arc[1:]
    return pts


WAYS = {n: way(n) for n in (1, 2, 4)}
for n, ps in WAYS.items():
    assert abs(length(ps) - math.pi * AB / 2) < 1e-3 and abs(ps[0][0]) < 1e-9 and abs(ps[-1][0] - AB) < 1e-9
assert abs(PI * AB / 2 - 12.56) < 1e-9


@figure("s7-circum-arcs", size=(FULL, 1.5), panels=3, share=True, alt="Three ways from A to B, which are 8 cm apart: one semicircle, two semicircles and four semicircles. Each way is 12.56 cm long.")
def circum_arcs(*cs):
    for c, n in zip(cs, (1, 2, 4)):
        kid(c)
        c.segment((0, 0), (AB, 0), color="muted", width=0.5, dash="dashed")
        c.path(WAYS[n], color="accent", width=1.5)
        c.point((0, 0), "A", pos="left")
        c.point((AB, 0), "B", pos="right")
        c.caption = {1: "one semicircle", 2: "two semicircles", 4: "four semicircles"}[n]
    cs[0].text((AB / 2, -0.1), "8 cm", pos="below")
