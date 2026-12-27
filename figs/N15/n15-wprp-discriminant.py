"""N15, Chapter 7, fig:wprp-discriminant. The real zeros w of w^3 - 3w + 2z as a curve over the z-line.

The curve is z = (3w - w^3)/2. The program checks the discriminant 108(1 - z^2) from the three computed zeros.
"""

import numpy as np

from mhb.figlib import FULL, figure

for z in (-1.7, -0.6, 0, 0.3, 1.4):
    w = np.roots([1, 0, -3, 2 * z])
    disc = np.prod([(w[i] - w[j]) ** 2 for i in range(3) for j in range(i)])
    assert np.isclose(disc, 108 * (1 - z * z))
    assert sum(abs(w.imag) < 1e-9) == (3 if abs(z) < 1 else 1)
assert np.allclose(np.sort(np.roots([1, 0, -3, 2]).real), [-2, 1, 1], atol=1e-6)

SCALE = 1.6   # the picture stretches z by SCALE
W = np.linspace(-2.2, 2.2, 161)
ALT = ("A curve like a mirrored letter S over a horizontal z-axis, with a vertical w-axis. Over z between minus 1 and 1 "
       "it has three points on each vertical line. Two dashed vertical lines at z = 1 and z = -1 touch it at a large dot, "
       "with w = 1 and w = -1 respectively, and there two zeros meet. A small dot on each of these lines marks the third "
       "zero, with w = -2 and w = 2 respectively. Farther out each vertical line meets the curve once.")


@figure("n15-wprp-discriminant", size=(0.95 * FULL, 2.7), alt=ALT)
def draw(c):
    c.axes(-3.6, 3.6, -2.3, 2.3, xlabel="z", ylabel="w", xticks=[-SCALE, SCALE], yticks=[-1, 1],
           xticklabels=["-1", "1"], over=0.15, zero="", halo=True)
    c.curve([(SCALE * (3 * w - w**3) / 2, w) for w in W], color="accent", width=1.2)
    for k in (1, -1):
        c.segment((k * SCALE, -2.25), (k * SCALE, 2.25), color="ink", width=0.5, dash="dashed")
        c.point((k * SCALE, k), color="ink", r=2.4)
        c.point((k * SCALE, -2 * k), color="ink", r=1.5)
    c.text((SCALE, 1), "two zeros meet", pos="right", size="footnotesize", gap=5)
    c.text((-SCALE, -1), "two zeros meet", pos="left", size="footnotesize", gap=5)
