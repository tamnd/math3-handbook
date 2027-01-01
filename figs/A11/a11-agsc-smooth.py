"""A11, Chapter 1, fig:agsc-smooth. Left: G_m as the curve xy = 1 with its tangent line at e = (1, 1). Right: the fat
point mu_p with its tangent line.

The program computes the tangent line at (1, 1) from the gradient (y, x) of xy - 1 and checks that it is x + y = 2. For
the right panel it checks, for p = 2, 3, 5, 7, that x^p - 1 = (x - 1)^p in F_p[x] (all middle binomial coefficients are
0 mod p), so O(mu_p) = k[x]/((x - 1)^p) has the one point x = 1, and the tangent space (m/m^2)^* has dimension 1.
"""

import math

from mhb.figlib import FILL, FULL, figure, tint

grad = (1.0, 1.0)                     # (y, x) at (1, 1)
direction = (1.0, -1.0)
assert math.isclose(grad[0] * direction[0] + grad[1] * direction[1], 0.0)
for p in (2, 3, 5, 7):
    assert all(math.comb(p, i) % p == 0 for i in range(1, p))

ALT = ("Two panels. Left: the coloured curve xy = 1 near the point e = (1, 1), with a grey tangent line through e, "
       "labelled Lie(G_m), and the words dim Lie = dim = 1. Right: one black dot e inside a small shaded disk, the fat "
       "point mu_p, with a grey tangent line through it, labelled Lie(mu_p), and the words dim Lie = 1, dim = 0.")


@figure("a11-agsc-smooth", size=(FULL * 0.85, 2.0), panels=2, alt=ALT)
def smooth(a, b):
    xs = [0.45 + 0.02 * i for i in range(91)]
    a.curve([(x, 1 / x) for x in xs])
    a.segment((0.3, 1.7), (1.85, 0.15), color="muted", width=0.8)
    a.point((1, 1), r=2.0)
    a.label((1, 1), "e", pos="above right", gap=4)
    a.label((1.85, 0.15), r"\operatorname{Lie}(\mathbb{G}_m)", pos="below right", color="muted")
    a.label((2.1, 1.35), r"xy = 1", pos="center", color="accent")
    a.label((1.1, -0.35), r"\dim \operatorname{Lie} = \dim = 1", pos="center", size="footnotesize")
    a.view(0.0, 2.6, -0.55, 2.3)
    b.circle((1, 1), 0.22, color=None, fill=tint("accent", 0.7), layer=FILL)
    b.segment((0.1, 1.0), (1.9, 1.0), color="muted", width=0.8)
    b.point((1, 1), r=2.0)
    b.label((1, 1.15), "e", pos="above", gap=4)
    b.label((1.9, 1.0), r"\operatorname{Lie}(\mu_p)", pos="right", color="muted")
    b.label((1.0, 0.55), r"\mu_p", pos="center", color="accent")
    b.label((1.1, -0.35), r"\dim \operatorname{Lie} = 1,\ \dim = 0", pos="center", size="footnotesize")
    b.view(0.0, 2.6, -0.55, 2.3)
