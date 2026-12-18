"""N6, Chapter 13, fig:haus-koch. Stages of the Koch curve and the open set condition.

The Koch curve K is the attractor of four similarities of ratio 1/3: f_1(z) = z/3, f_2(z) = e^(i pi/3) z/3 + 1/3,
f_3(z) = e^(-i pi/3) z/3 + 1/2 + i sqrt(3)/6 and f_4(z) = z/3 + 2/3, in complex notation. Stage k replaces each
segment of stage k - 1 by four segments of a third of its length, so stage k has 4^k segments and length (4/3)^k.
The panels show the stages 0, 1, 2 and 4. In the first two panels the open triangle V with corners 0, 1 and 1/2 + i
sqrt(3)/6 is shaded, and in the second panel its four images f_i(V) are shaded darker: they lie in V and do not
overlap, so the open set condition holds.

The program checks the counts and lengths of the stages, that the corners of each f_i(V) lie in the closed triangle
V (so f_i(V) lies in V, as V is convex), and that no point of a 400 x 140 grid over V lies inside two of the f_i(V).
"""

import cmath
import math

from mhb.figlib import FULL, figure

W = cmath.exp(1j * math.pi / 3)
MAPS = [lambda z: z / 3, lambda z: W * z / 3 + 1 / 3, lambda z: W.conjugate() * z / 3 + 0.5 + 1j * math.sqrt(3) / 6,
        lambda z: z / 3 + 2 / 3]
H = math.sqrt(3) / 6
V = [0j, 1 + 0j, 0.5 + 1j * H]


def stage(k):
    pts = [0j, 1 + 0j]
    for _ in range(k):
        new = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            d = (b - a) / 3
            new += [a + d, a + d + d * W, a + 2 * d, b]
        pts = new
    return pts


STAGES = {k: stage(k) for k in (0, 1, 2, 4)}
for k, pts in STAGES.items():
    assert len(pts) == 4 ** k + 1
    assert abs(sum(abs(b - a) for a, b in zip(pts, pts[1:])) - (4 / 3) ** k) < 1e-9
# Stage 1 is the union of the images of stage 0.
assert all(min(abs(f(z) - p) for p in STAGES[1]) < 1e-12 for f in MAPS for z in STAGES[0])


def inside(z, tri, eps=1e-12):
    a, b, c = tri
    def side(p, q, r):
        return ((q - p).conjugate() * (r - p)).imag
    s = side(a, b, c)
    return side(a, b, z) * s > eps and side(b, c, z) * s > eps and side(c, a, z) * s > eps


def in_closed(z):
    return z.imag >= -1e-12 and z.imag <= 2 * H * z.real + 1e-12 and z.imag <= 2 * H * (1 - z.real) + 1e-12


IMAGES = [[f(z) for z in V] for f in MAPS]
assert all(in_closed(z) for tri in IMAGES for z in tri)
for i in range(400):
    for j in range(140):
        z = (i + 0.5) / 400 + 1j * (j + 0.5) / 140 * H
        assert sum(inside(z, tri) for tri in IMAGES) <= 1

ALT = ("Four panels side by side. First: a segment under a flat shaded triangle. Second: the first stage, four "
       "segments with a peak in the middle, over the same triangle with four smaller darker triangles inside it."
       " Third and fourth: the stages 2 and 4, a curve with more and more small peaks.")


def xy(pts):
    return [(z.real, z.imag) for z in pts]


@figure("n6-haus-koch", size=(FULL, 1.25), panels=4, alt=ALT)
def koch(a, b, c, d):
    for canvas, k in zip((a, b, c, d), (0, 1, 2, 4)):
        if k < 2:
            canvas.region(xy(V), color="series1", k=0.85)
        if k == 1:
            for tri in IMAGES:
                canvas.region(xy(tri), color="series1", k=0.55, edge="series1")
        canvas.path(xy(STAGES[k]), color="ink", width=0.8 if k < 4 else 0.5)
        canvas.view(-0.03, 1.03, -0.05, 0.33)
        canvas.caption = rf"stage ${k}$"
