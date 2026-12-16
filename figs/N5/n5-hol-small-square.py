"""N5, Chapter 1, fig:hol-small-square.

(a) The square with corners z0 = 1 + 0.5i, z0 + h, z0 + h + ih and z0 + ih, with h = 0.3. (b) Its image under
f(z) = z^2 (solid) and the image of the square under the linear map z -> f(z0) + f'(z0)(z - z0) (dashed). Here
f'(z0) = 2z0 = 2 + i, with modulus sqrt 5 = 2.236 and argument arctan(1/2) = 0.464, about 26.6 degrees. The dashed
square is turned by this angle and scaled by sqrt 5. The image of the square differs from it at each corner by at most
h^2 sqrt 2 = 0.18, the size of the term (z - z0)^2.

The method: the program computes both images, checks the modulus and argument of f'(z0), and checks the distances
|(z - z0)^2| at the corners.
"""

import cmath
import math

from mhb.figlib import FULL, figure

Z0 = 1 + 0.5j
H = 0.3
D = 2 * Z0
assert abs(abs(D) - math.sqrt(5)) < 1e-12 and round(cmath.phase(D), 3) == 0.464
EDGE = [Z0 + H * t / 30 for t in range(31)] + [Z0 + H + 1j * H * t / 30 for t in range(31)] + \
       [Z0 + H + 1j * H - H * t / 30 for t in range(31)] + [Z0 + 1j * H - 1j * H * t / 30 for t in range(31)]
CORNERS = [Z0, Z0 + H, Z0 + H + 1j * H, Z0 + 1j * H]
gaps = [abs(z * z - (Z0 * Z0 + D * (z - Z0))) for z in CORNERS]
assert abs(max(gaps) - 2 * H * H) < 1e-12 and round(max(gaps), 2) == 0.18
ALT = ("Two panels. Left: a small square near the point 1 + 0.5i. Right: its image under z squared, a slightly curved "
       "quadrilateral, and a dashed square turned by about 27 degrees and scaled by about 2.2 that lies close to it.")


def xy(z):
    return (z.real, z.imag)


@figure("n5-hol-small-square", size=(FULL * 0.8, 2.0), panels=2, share=False, alt=ALT)
def small(a, b):
    a.view(0.6, 1.6, 0.2, 1.15)
    a.region([xy(z) for z in EDGE], color="accent", k=0.75, edge="accent")
    a.point(xy(Z0), label="z_0", pos="below left")
    a.caption = "a square of side $0.3$"
    b.view(0.3, 2.2, 0.6, 2.4)
    b.region([xy(z * z) for z in EDGE], color="accent", k=0.75, edge="accent")
    b.polygon([xy(Z0 * Z0 + D * (z - Z0)) for z in CORNERS], color="ink", width=0.6, dash="dashed")
    b.point(xy(Z0 * Z0), label="z_0^2", pos="below left")
    b.caption = "its image under $z^2$"
