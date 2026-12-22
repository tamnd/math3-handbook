"""A1, Chapter 6, fig:perspective. The perspective projection from the side, and the vanishing point of a floor.

(a) A side view: the eye at the origin, the screen at the depth d = 1, and two points with the height h = 1.2 at the
depths 2 and 4. Their rays meet the screen at the heights d h / 2 = 0.6 and d h / 4 = 0.3, in the ratio 2 : 1.
(b) The floor y = -1 below the eye, with the lines x = -2, ..., 2 that run away from the eye and the lines across it
at the depths 1.5, 2.5, ..., 9.5. The method: the program projects each point with the matrix P of the text and the
division by w (c6kit.perspective), and checks that the images of the far points of the lines x = const tend to
(0, 0), the projection of the direction (0, 0, -1, 0).
"""

import numpy as np
from c6kit import perspective

from mhb.figlib import FULL, figure, style

D, H = 1.0, 1.2
DEPTHS = (2.0, 4.0)
HITS = [perspective((0.0, H, -z), D)[1] for z in DEPTHS]
assert np.allclose(HITS, (0.6, 0.3)) and np.isclose(HITS[0] / HITS[1], 2)
XS = range(-2, 3)
ACROSS = [1.5 + k for k in range(9)]
for x in XS:
    assert np.linalg.norm(perspective((x, -1.0, -1e6), D)) < 1e-5      # every line x = const tends to (0, 0)
FAR = 400.0


ALT = ("(a) The eye at the left of an axis minus z, a screen line d, and equal bars at 2 and 4; rays from the eye "
       "to their tops cross the screen at dots 0.6 and 0.3. (b) Floor lines converge to a dot labelled vanishing "
       "point on a dashed horizon, the cross lines crowding toward it.")


@figure("a1-perspective", size=(FULL, 1.9), panels=2, share=False, ratios=(1.1, 1), alt=ALT)
def perspective_fig(a, b):
    a.segment((0, 0), (4.7, 0), color="muted", width=style.AXIS, arrow="->")
    a.label((4.7, 0), "-z", pos="below left")
    a.segment((D, -0.25), (D, 1.45), color="ink", width=style.VECTOR)
    a.label((D, -0.25), "d", pos="below")
    for z, y in zip(DEPTHS, HITS, strict=True):
        a.segment((0, 0), (z, H), color="muted", width=style.CONSTR)
        a.segment((z, 0), (z, H), color="accent", width=style.CURVE)
        a.label((z, 0), f"{z:g}", pos="below", size="footnotesize")
        a.point((D, y), color="accent")
        a.label((D, y), f"{y:g}", pos="left", size="footnotesize", halo=True)  # on the lines of sight
    a.point((0, 0), label=r"\text{eye}", pos="left")
    b.view(-1.25, 1.25, -0.75, 0.28)
    b.segment((-1.25, 0), (1.25, 0), color="muted", width=style.CTRL, dash="dashed")
    for x in XS:
        b.segment(perspective((x, -1.0, -1.0), D), perspective((x, -1.0, -FAR), D), color="accent",
                  width=style.VECTOR)
    for z in ACROSS:
        b.segment(perspective((-2, -1.0, -z), D), perspective((2, -1.0, -z), D), color="ink", width=style.CONSTR)
    b.point((0, 0), color="accent")
    b.text((0.05, 0.03), "vanishing point", pos="above right", size="footnotesize")
    a.caption = "the side view"
    b.caption = "a floor and its vanishing point"
