"""G5, Chapter 7, fig:exc-mv-klein. The Klein bottle as the union of two open Mobius bands.

The square [0, 1]^2 gives the Klein bottle by the gluings (0, y) ~ (1, y), the sides b, and (x, 1) ~ (1 - x, 0),
the sides a with a flip. The band U is the set x < 0.3 or x > 0.7, about the glued sides, and the band V is the set
0.2 < x < 0.8, about the middle line x = 1/2. Panel (a) tints both. Panel (b) tints the overlap, the strips
0.2 < x < 0.3 and 0.7 < x < 0.8, and draws the core gamma: up the line x = 1/4, across the top to the bottom at
x = 3/4, and up again. The program checks that the flip maps U and V to themselves and reverses each of them, that it
swaps the two strips of the overlap, and that gamma closes up after two passes.
"""

import numpy as np

from mhb.figlib import WIDE, figure, tint

UL, UR = 0.3, 0.7
VL, VR = 0.2, 0.8


def flip(x):
    return 1 - x


def in_u(x):
    return x < UL or x > UR


def in_v(x):
    return VL < x < VR


XS = np.linspace(0.001, 0.999, 999)
for x in XS:
    assert in_u(x) == in_u(flip(x)) and in_v(x) == in_v(flip(x))
STRIPS = [(VL, UL), (UR, VR)]
assert all(in_u(x) and in_v(x) for a, b in STRIPS for x in np.linspace(a + 1e-6, b - 1e-6, 50))
assert all((in_u(x) and in_v(x)) == any(a < x < b for a, b in STRIPS) for x in XS)
assert abs(flip(sum(STRIPS[0]) / 2) - sum(STRIPS[1]) / 2) < 1e-12
G0 = sum(STRIPS[0]) / 2
assert abs(flip(flip(G0)) - G0) < 1e-12 and abs(flip(G0) - G0) > 0.1

ALT = ("Two copies of a square. Its left and right sides carry arrows b that point up, and its top and bottom sides "
       "carry arrows a that point in opposite directions. In the first square, the strips at the left and right edges "
       "form the band U and a wide middle strip forms the band V; they overlap in two thin vertical strips. In the "
       "second square only the two thin strips are tinted, and a coloured path gamma goes up the left strip, leaves at "
       "the top, comes back at the bottom of the right strip and goes up it.")


def square(c):
    c.view(-0.25, 1.25, -0.22, 1.12)
    c.arrow((0.0, 0.0), (0.0, 1.0), width=0.9, label="b", pos="left", at=0.55)
    c.arrow((1.0, 0.0), (1.0, 1.0), width=0.9, label="b", pos="right", at=0.55)
    c.arrow((0.0, 0.0), (1.0, 0.0), width=0.9, label="a", pos="below", at=0.55)
    c.arrow((1.0, 1.0), (0.0, 1.0), width=0.9, label="a", pos="above", at=0.55)


def strip(c, x0, x1, k):
    c.region([(x0, 0), (x1, 0), (x1, 1), (x0, 1)], k=k)


@figure("g5-exc-mv-klein", size=(WIDE, 1.9), panels=2, alt=ALT)
def plot(a, b):
    strip(a, 0.0, UL, 0.25)
    strip(a, UR, 1.0, 0.25)
    strip(a, VL, VR, 0.12)
    square(a)
    a.segment((0.5, 0.0), (0.5, 1.0), color="muted", width=0.6, dash="dashed")
    a.label((0.12, 0.5), "U", pos="center")
    a.label((0.5, 0.5), "V", pos="center")
    a.label((-0.25, -0.2), "(a)", pos="right", math=False)
    for x0, x1 in STRIPS:
        strip(b, x0, x1, 0.3)
    square(b)
    g1 = flip(G0)
    b.arrow((G0, 0.0), (G0, 1.0), color="accent", width=1.3, at=0.5)
    b.arrow((g1, 0.0), (g1, 1.0), color="accent", width=1.3, at=0.5)
    b.label((G0, 0.3), "\\gamma", pos="left", color="accent", halo=True)
    b.label((-0.25, -0.2), "(b)", pos="right", math=False)
