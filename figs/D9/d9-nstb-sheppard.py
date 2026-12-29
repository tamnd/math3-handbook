"""D9, Chapter 4, fig:nstb-sheppard. Sheppard's formula for rho = 1/2. Panel (a): the quarter plane X <= 0, Y <= 0
with three ellipses of constant density of (X, Y). Panel (b): the same set in the coordinates (Z_1, Z_2), with
X = Z_1 and Y = rho Z_1 + s Z_2: a sector of angle pi/2 + arcsin rho = 2 pi / 3 between the directions 150 and 270
degrees.

The program checks that the map z -> (z_1, rho z_1 + s z_2) takes the sector exactly into the quarter plane on a
grid of angles, that the sector has the probability 1/3 = 1/4 + arcsin(1/2)/(2 pi), and that a sample of 200000
normal pairs with a fixed seed gives a frequency within 0.005 of 1/3.
"""

import math
import random

from mhb.figlib import figure, style

RHO = 0.5
S = math.sqrt(1 - RHO ** 2)
TH = math.asin(RHO)
A0, A1 = math.degrees(math.pi - TH), 270.0
assert abs(A0 - 150) < 1e-9 and abs((A1 - A0) - 120) < 1e-9


def to_xy(z1, z2):
    return z1, RHO * z1 + S * z2


for k in range(3600):
    phi = 2 * math.pi * (k + 0.5) / 3600
    x, y = to_xy(math.cos(phi), math.sin(phi))
    inside = A0 < math.degrees(phi) < A1
    assert inside == (x < 0 and y < 0), phi
P = (math.pi / 2 + TH) / (2 * math.pi)
assert abs(P - 1 / 3) < 1e-12 and abs(P - (0.25 + TH / (2 * math.pi))) < 1e-12
rng = random.Random(4)
hits = 0
for _ in range(200000):
    x, y = to_xy(rng.gauss(0, 1), rng.gauss(0, 1))
    hits += x <= 0 and y <= 0
assert abs(hits / 200000 - 1 / 3) < 0.005

L = 2.6
RADII = (0.7, 1.4, 2.1)

ALT = ("Two panels. Left: axes X and Y with the lower left quarter shaded, and three nested ellipses centred at "
       "the origin, tilted along the diagonal. Right: axes Z_1 and Z_2 with three circles centred at the origin and "
       "a shaded sector from the direction 150 degrees to the direction 270 degrees, which is straight down. A small "
       "arc marks the angle of the sector, and the label 2 pi over 3 stands inside the sector.")


@figure("d9-nstb-sheppard", size=(5.0, 2.45), panels=2, alt=ALT)
def draw(a, b):
    a.axes(-L, L, -L, L, xlabel="X", ylabel="Y", xticks=[], yticks=[], over=0.1)
    a.region([(-L, 0), (0, 0), (0, -L), (-L, -L)], color="series2", k=0.75)
    for r in RADII:
        a.curve([to_xy(r * math.cos(t / 60 * math.pi), r * math.sin(t / 60 * math.pi)) for t in range(121)],
                color="series1", width=style.CTRL)
    b.axes(-L, L, -L, L, xlabel="Z_1", ylabel="Z_2", xticks=[], yticks=[], over=0.1)
    sec = [(0, 0)] + [(2.1 * math.cos(math.radians(A0 + (A1 - A0) * t / 60)),
                       2.1 * math.sin(math.radians(A0 + (A1 - A0) * t / 60))) for t in range(61)]
    b.region(sec, color="series2", k=0.75)
    for r in RADII:
        b.circle((0, 0), r, color="series1", width=style.CTRL)
    b.segment((0, 0), (2.1 * math.cos(math.radians(A0)), 2.1 * math.sin(math.radians(A0))), color="ink",
              width=style.VECTOR)
    b.segment((0, 0), (0, -2.1), color="ink", width=style.VECTOR)
    b.arc((0, 0), 0.45, A0, A1, color="ink", width=style.CTRL)
    b.label((1.2 * math.cos(math.radians(212)), 1.2 * math.sin(math.radians(212))), r"\tfrac{2\pi}{3}",
            pos="center", size="footnotesize")
