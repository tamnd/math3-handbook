"""G6, Chapter 5, fig:divl-twisted-cubic. The twisted cubic (t, t^2, t^3) and a plane through three of its points.

The curve for -1 <= t <= 1 and its projection (t, t^2) to the bottom plane, drawn at the height -1.25. The marked
points are t = -0.8, 0.1 and 0.7. Their sum is 0, so the plane through them is Z = 0.57 X - 0.056. The program checks
that the plane contains the three points, and that t^3 - 0.57 t + 0.056 has no other root.
"""

import numpy as np

from mhb.figlib import FULL, figure

TS = (-0.8, 0.1, 0.7)
E2 = TS[0] * TS[1] + TS[0] * TS[2] + TS[1] * TS[2]
E3 = TS[0] * TS[1] * TS[2]
assert abs(sum(TS)) < 1e-12 and abs(E2 + 0.57) < 1e-12 and abs(E3 + 0.056) < 1e-12
assert np.allclose(sorted(np.roots([1, 0, E2, -E3]).real), TS)
BOTTOM = -1.25


def plane(x, y):
    return (x, y, -E2 * x + E3)


assert all(abs(plane(t, t * t)[2] - t ** 3) < 1e-12 for t in TS)

ALT = ("A space curve rises from the lower left to the upper right and crosses a tinted plane in three marked points. "
       "Below it, on a grey horizontal rectangle, is its projection, an arc of a parabola.")


@figure("g6-divl-twisted-cubic", size=(FULL * 0.62, 2.4), view=(-60, 22), alt=ALT)
def plot(c):
    t = np.linspace(-1, 1, 161)
    c.polygon3([(-1.1, -0.1, BOTTOM), (1.1, -0.1, BOTTOM), (1.1, 1.1, BOTTOM), (-1.1, 1.1, BOTTOM)], fill="muted",
               k=0.88, opacity=0.6)
    c.path([(s, s * s, BOTTOM) for s in t], color="muted", width=1.0)
    c.polygon3([plane(-1.05, -0.1), plane(1.05, -0.1), plane(1.05, 1.1), plane(-1.05, 1.1)], fill="accent", k=0.8,
               opacity=0.6)
    c.path([(s, s * s, s ** 3) for s in t], color="accent", width=1.4)
    for s in TS:
        c.segment((s, s * s, s ** 3), (s, s * s, BOTTOM), color="muted", width=0.4, dash="dashed")
        c.point((s, s * s, s ** 3), r=2.0)
    c.label((1, 1, 1), "(t, t^2, t^3)", pos="above left", size="footnotesize")
    c.label((0.38, 0.38 ** 2, BOTTOM), "(t, t^2)", pos="above", size="footnotesize", gap=5)
