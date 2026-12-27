"""N15, Chapter 7, fig:wprp-split. The real points of w^2 = z^2 + z^3, and the same curve near 0.

With w = tz the curve is z = t^2 - 1, w = t(t^2 - 1). The two branches near 0 belong to t near 1 and t near -1.
"""

import numpy as np

from mhb.figlib import FULL, figure

E = 0.2


def point(t):
    return t * t - 1, t * (t * t - 1)


T = np.linspace(-1.32, 1.32, 241)
assert all(np.isclose(w * w, z * z + z**3) for z, w in map(point, T))
NEAR = [t for t in np.linspace(-1.5, 1.5, 3001) if max(map(abs, point(t))) <= E]
PLUS, MINUS = [point(t) for t in NEAR if t > 0], [point(t) for t in NEAR if t < 0]
assert all(np.isclose(w, z * (1 + z) ** 0.5) for z, w in PLUS)
ALT = ("Two panels. On the left, a curve comes from the lower right, passes through 0, makes a loop to minus 1 on the "
       "z-axis, passes through 0 again and leaves to the upper right. A small square lies around 0. On the right, the "
       "square is enlarged: two slightly bent branches cross at 0, near two dashed lines, the tangents w = z and "
       "w = -z.")


@figure("n15-wprp-split", size=(0.9 * FULL, 2.4), panels=2, share=False, alt=ALT)
def draw(a, b):
    a.axes(-1.2, 1.0, -1.1, 1.1, xlabel="z", ylabel="w", xticks=[], yticks=[], over=0.12, zero="")
    a.curve([point(t) for t in T], color="accent", width=1.0)
    a.label((-1, 0), "-1", pos="below left", size="footnotesize", gap=2)
    a.polygon([(-E, -E), (E, -E), (E, E), (-E, E)], color="ink", width=0.6)
    s = 1.12 * E
    b.axes(-s, s, -s, s, xlabel="z", ylabel="w", xticks=[], yticks=[], over=0.02, zero="")
    b.polygon([(-E, -E), (E, -E), (E, E), (-E, E)], color="ink", width=0.6)
    b.label((-E, -E), "-0.2", pos="below", size="footnotesize")
    b.label((E, -E), "0.2", pos="below", size="footnotesize")
    for k in (1, -1):
        b.segment((-E, -k * E), (E, k * E), color="ink", width=0.5, dash="dashed")
    for branch in (PLUS, MINUS):
        b.curve(branch, color="accent", width=1.2)
    a.caption = "the whole curve"
    b.caption = "the square around 0"
