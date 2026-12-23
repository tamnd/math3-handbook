"""G12, Chapter 1, fig:gliea-axb.

The group of the maps x -> a x + b with a > 0 as a half-plane, with b to the right and a upward. (a) The left-invariant
fields a d_a (accent) and a d_b (ink). (b) The right-invariant fields a d_a + b d_b (accent) and d_b (ink). The arrows
are 0.28 times the vectors.

The program finds the fields by difference quotients of the translations and compares them with the formulas.
"""

import numpy as np

from mhb.figlib import FULL, figure


def product(g, h):
    """(a, b)(a', b') = (a a', a b' + b)."""
    return np.array([g[0] * h[0], g[0] * h[1] + g[1]])


E = np.array([1.0, 0.0])
V = (np.array([1.0, 0.0]), np.array([0.0, 1.0]))
LEFT = (lambda a, b: np.array([a, 0.0]), lambda a, b: np.array([0.0, a]))
RIGHT = (lambda a, b: np.array([a, b]), lambda a, b: np.array([0.0, 1.0]))
AS, BS = (0.5, 1.0, 1.5, 2.0), (-1.4, -0.7, 0.0, 0.7, 1.4)
h = 1e-6
for a in AS:
    for b in BS:
        g = np.array([a, b])
        for v, f, k in zip(V, LEFT, RIGHT):
            assert np.allclose((product(g, E + h * v) - product(g, E - h * v)) / (2 * h), f(a, b), atol=1e-7)
            assert np.allclose((product(E + h * v, g) - product(E - h * v, g)) / (2 * h), k(a, b), atol=1e-7)
for f, k in zip(LEFT, RIGHT):
    assert np.allclose(f(*E), k(*E))
SCALE = 0.28
ALT = ("Two half-planes with arrows at the points of a grid. On the left the arrows go up and to the right, and they are "
       "longer higher up. On the right one arrow at each point goes away from the origin, and the other one goes to the "
       "right with the same length everywhere.")


@figure("g12-gliea-axb", size=(FULL, 2.55), panels=2, alt=ALT)
def axb(l, r):
    for ax, (f, k) in ((l, LEFT), (r, RIGHT)):
        ax.path([(-2.05, 0), (2.35, 0)], color="ink", width=0.5, arrow="->", dash="dashed", layer=0)
        ax.label((2.35, 0), "b", pos="below", gap=3)
        ax.path([(-2.05, 0), (-2.05, 2.85)], color="ink", width=0.5, arrow="->", layer=0)
        ax.label((-2.05, 2.85), "a", pos="right", gap=3)
        ax.tick((-2.05, 1), (1, 0))
        ax.label((-2.05, 1), "1", pos="left", gap=3, size="footnotesize")
        for a in AS:
            for b in BS:
                p = np.array([b, a])
                for fld, c in ((k, "ink"), (f, "accent")):
                    ax.arrow(p, p + SCALE * fld(a, b)[::-1], color=c, width=0.7)
        ax.point((0, 1), "e", pos="below left", r=2.0)
    l.caption, r.caption = "$v_1^L$, $v_2^L$", "$v_1^R$, $v_2^R$"
