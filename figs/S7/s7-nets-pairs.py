"""S7, Chapter 11, fig:nets-pairs. The same box three times, l long, w wide and h high. (a) The top and the bottom
are shaded. (b) The front and the back are shaded. (c) The left and the right are shaded. The face of each pair at
the back is shaded lightly through the box.

Method: box() and solid() of s7_nets draw the box. The asserts check that the face in view and the face behind it
in each pair have the same area: l x w for the top and the bottom, l x h for the front and the back, w x h for the
two ends, which is the reason for the formula 2 x (lw + lh + wh) of prop:nets-box-surface.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_nets import SHADE, box, kid, proj, solid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, H, W = 5.0, 2.4, 3.0
V, F = box(L, H, W)
# faces: front, back, bottom, top, left, right; the pairs are (front, back), (bottom, top), (left, right)
PAIRS = [(3, 2), (0, 1), (5, 4)]


def area(face):
    pts = [V[i] for i in face]
    sides = sorted({abs(p[k] - q[k]) for p, q in zip(pts, pts[1:] + pts[:1]) for k in range(3)} - {0.0})
    return sides[0] * sides[1]


assert [area(F[i]) for i in (3, 2, 0, 1, 5, 4)] == [L * W, L * W, L * H, L * H, H * W, H * W]


@figure("s7-nets-pairs", size=(FULL, 1.25), panels=3, share=True, alt="The same box three times. In the first the top and the bottom are shaded, in the second the front and the back, in the third the two ends.")
def nets_pairs(a, b, c):
    for p, (seen, back), cap in zip((a, b, c), PAIRS, ("top and bottom", "front and back", "left and right")):
        kid(p)
        fills = ["white"] * 6
        fills[seen] = SHADE
        solid(p, V, F, fills=fills)
        p.polygon([proj(V[i]) for i in F[back]], fill=SHADE, color=None, opacity=0.35)
        p.label(proj((L / 2, 0, 0)), "l", pos="below")
        p.label(proj((L, 0, W / 2)), "w", pos="below right")
        p.label(proj((0, H / 2, 0)), "h", pos="left")
        p.caption = cap
