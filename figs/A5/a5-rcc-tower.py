"""A5, Chapter 3, fig:rcc-tower. A tower of quadratic extensions and the points it makes.

Left: K_0 = Q, K_1 = Q(sqrt 3), K_2 = K_1(sqrt(2 + sqrt 3)), K_3 = K_2(i), each of degree 2 over the one below.
Right: the new point at each level: sqrt 3, sqrt(2 + sqrt 3) = 2 cos 15 degrees, and e^(i pi/12) on the unit circle,
whose real part is half the second point. The program checks these identities.
"""

import cmath
import math

from mhb.figlib import figure

S3 = math.sqrt(3)
T = math.sqrt(2 + S3)
assert abs(T - 2 * math.cos(math.radians(15))) < 1e-12
assert abs(T - (math.sqrt(6) + math.sqrt(2)) / 2) < 1e-12
E = cmath.exp(1j * math.pi / 12)
assert abs(E.real - T / 2) < 1e-12 and abs(E.imag - math.sqrt(1 - T * T / 4)) < 1e-12

ALT = ("Two panels. Left: four boxes stacked: K0 = Q, K1 = Q of root 3, K2 = K1 of the root of 2 plus root 3, "
       "K3 = K2 of i, joined by lines marked 2. Right: the unit circle and the real axis with the points root 3 and "
       "2 cos 15 degrees marked on the axis, and the point e to the i pi over 12 on the circle above half of the "
       "second point.")

LEVELS = [r"K_0 = \mathbb{Q}", r"K_1 = \mathbb{Q}(\sqrt{3})", r"K_2 = K_1\bigl(\sqrt{2 + \sqrt{3}}\bigr)",
          r"K_3 = K_2(i)"]
HALF = [0.62, 0.95, 1.25, 0.72]


@figure("a5-rcc-tower", size=(5.3, 2.4), panels=2, share=False, ratios=(1, 1.1), alt=ALT)
def tower(a, b):
    ys = [0, 1, 2, 3]
    for k in range(3):
        a.segment((0, ys[k] + 0.25), (0, ys[k + 1] - 0.25), color="ink", width=0.6)
        a.label((0, ys[k] + 0.5), "2", pos="right", color="accent", size="footnotesize")
    for y, name, w in zip(ys, LEVELS, HALF):
        a.rounded_rect(-w, y - 0.25, w, y + 0.25, 0.1, color="ink", width=0.6, fill="white")
        a.label((0, y), name, pos="center")

    b.axes(-0.3, 2.1, -0.3, 1.1, xlabel="", ylabel="", xticks=(), yticks=(), zero="0")
    b.arc((0, 0), 1, 0, 90, color="muted", width=0.5)
    b.helper((E.real, 0), (E.real, E.imag))
    b.point((S3, 0), r"\sqrt{3}", pos="below", r=2.2, color="accent", lcolor="ink")
    b.point((T, 0), r"2\cos 15^\circ", pos="above", r=2.2, color="accent", lcolor="ink")
    b.point((E.real, E.imag), r"e^{i\pi/12}", pos="above right", r=2.2, color="accent", lcolor="ink")
    b.point((1, 0), "1", pos="below", r=1.5)
