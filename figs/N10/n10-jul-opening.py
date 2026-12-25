"""N10, Chapter 13, fig:jul-opening. The Mandelbrot set and four filled Julia sets.

The Mandelbrot set M is drawn as the inside of the curve |f_c^40(0)| = 2 in the c-plane, on a grid of 420 by 375 points
over [-2.15, 0.65] x [-1.25, 1.25], simplified to 0.6 of a cell (julkit). The four marked parameters are c = -1, the
rabbit c = -0.1226 + 0.7449i, c = i and c = -0.8 + 0.4i. The program checks that the orbit of 0 stays in the disc of
radius 2 for 2000 steps for the first three, and that for c = -0.8 + 0.4i it leaves that disc at step 7, so the
fourth parameter lies outside M. On the right the filled Julia sets K_c of the four parameters are drawn at the scale
0.36, as the insides of the curves |f_c^n(z)| = 2 with n = 40, 40, 8 and 10 on grids of 170 by 170 points over
[-1.7, 1.7]^2. For c = i the set K_c has no interior, and n = 8 shows a thickened tree; for c = -0.8 + 0.4i it is a
Cantor set, and n = 10 shows clusters of pieces.
"""

from julkit import RABBIT, modulus_field, orbit, outlines, plane

from mhb.figlib import FULL, figure, style
from mhb.figlib.tikz import tint

X0, X1, Y0, Y1 = -2.15, 0.65, -1.25, 1.25
C = plane(X0, X1, Y0, Y1, 420, 375)
MSET = outlines(modulus_field(C, C, 39), 2.0, X0, X1, Y0, Y1)

PARAMS = [complex(-1, 0), RABBIT, 1j, complex(-0.8, 0.4)]
NS = [40, 40, 8, 10]
LABELS = ["c = -1", r"c \approx -0.12 + 0.74i", "c = i", "c = -0.8 + 0.4i"]


def escape_step(c, nmax=2000):
    z = 0
    for n in range(1, nmax + 1):
        z = z * z + c
        if abs(z) > 2:
            return n
    return None


assert [escape_step(p) for p in PARAMS] == [None, None, None, 7]
assert orbit(1j, 0, 4)[2:] == [complex(-1, 1), -1j, complex(-1, 1)]

S, B = 0.36, 1.7
CENTRES = [(1.45, 0.62), (2.8, 0.62), (1.45, -0.68), (2.8, -0.68)]
Z = plane(-B, B, -B, B, 170, 170)
SMALL = []
for p, n, (u, v) in zip(PARAMS, NS, CENTRES):
    shapes = outlines(modulus_field(p, Z, n), 2.0, -B, B, -B, B)
    SMALL.append([[(u + S * x, v + S * y) for x, y in s] for s in shapes])

ALT = ("Left: the Mandelbrot set, a dark heart-shaped body with a round bulb on its left, smaller bulbs around both "
       "and a spike to the left, with four numbered points. Right: four small dark shapes, numbered alike: a chain of "
       "round blobs, a rabbit with three ears, a thin branching tree, and a dust of small clusters.")


@figure("n10-jul-opening", size=(FULL, 2.5), aspect="equal", alt=ALT)
def opening(c):
    c.view(X0, 3.45, Y0, Y1)
    c.segment((-2, 0), (-1.4, 0), color=tint("ink", 0.55), width=0.7)     # the spike, too thin for the grid
    for s in MSET:
        c.path(s, color=None, closed=True, fill=tint("ink", 0.55))
    for k, (p, shapes, (u, v), lab) in enumerate(zip(PARAMS, SMALL, CENTRES, LABELS), 1):
        c.point((p.real, p.imag), color="accent")
        c.label((p.real, p.imag), str(k), pos=("above left", "right", "above left", "below left")[k - 1],
                gap=8 if k == 2 else 2.2, size="footnotesize", color="accent")
        for s in shapes:
            c.path(s, color=None, closed=True, fill=tint("ink", 0.35))
        c.label((u - S * B, v + S * B), str(k), pos="right", size="footnotesize", color="accent")
        c.label((u, v - S * B), lab, pos="below", size="scriptsize")
