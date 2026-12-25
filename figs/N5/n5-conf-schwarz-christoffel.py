"""N5, Chapter 9, fig:conf-schwarz-christoffel.

(a) The upper half plane with the prevertices +-1 and +-2, half circles |z| = r and rays from 0. (b) Their images
under f(z) = int_0^z dt / (sqrt(1 - t^2) sqrt(1 - k^2 t^2)) with k = 1/2: curves in the rectangle with the corners +-K
and +-K + iK', where K = 1.6858 and K' = 2.1565. The half circle |z| = sqrt(2) goes to the segment from K + iK'/2
to -K + iK'/2.

The method: the program computes K and K' by Simpson's rule after the substitutions of the text and checks them
against the arithmetic-geometric mean. It integrates f' step by step along each ray from 0 and along each half circle
from ir, checks that the images stay in the rectangle, and that the half circle of radius sqrt(2) stays on the line
Im w = K'/2 and ends at +-K + iK'/2.
"""

import cmath
import math

from mhb.figlib import FULL, figure

KM = 0.5


def simpson(g, a, b, n=400):
    h = (b - a) / n
    s = g(a) + g(b) + sum((4 if j % 2 else 2) * g(a + j * h) for j in range(1, n))
    return s * h / 3


def agm(a, b):
    while abs(a - b) > 1e-15:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


K = simpson(lambda u: 1 / math.sqrt(1 - KM ** 2 * math.sin(u) ** 2), 0, math.pi / 2)
KP = simpson(lambda u: 2 / (KM * math.sqrt((2 + (1 / KM - 1) * math.sin(u) ** 2)
                                              * (1 / KM + 1 + (1 / KM - 1) * math.sin(u) ** 2))), 0, math.pi / 2)
assert abs(K - math.pi / (2 * agm(1, math.sqrt(1 - KM ** 2)))) < 1e-12
assert abs(KP - math.pi / (2 * agm(1, KM))) < 1e-12
assert round(K, 4) == 1.6858 and round(KP, 4) == 2.1565


def fprime(z):
    return 1 / (cmath.sqrt(1 - z * z) * cmath.sqrt(1 - KM ** 2 * z * z))


def along(path, w0):
    """Integrate f' along the polygon through the points of path, starting with the value w0."""
    out = [w0]
    for p, q in zip(path, path[1:]):
        out.append(out[-1] + (q - p) * simpson(lambda s: fprime(p + s * (q - p)), 0, 1, 8))
    return out


def ray(t, n=240):
    rs = [3 * j / 120 for j in range(121)] + [3 * math.exp(4.5 * j / 120) for j in range(1, n - 120 + 1)]
    return [r * cmath.exp(1j * t) for r in rs]


def half_circle(r, n=240):
    top = 1j * r
    fi = along([1j * r * j / 200 for j in range(201)], 0)[-1]
    right = along([r * cmath.exp(1j * (math.pi / 2 - math.pi / 2 * j / n)) for j in range(n + 1)], fi)
    left = along([r * cmath.exp(1j * (math.pi / 2 + math.pi / 2 * j / n)) for j in range(n + 1)], fi)
    return left[::-1] + right[1:], top


RAYT = [k * math.pi / 6 for k in range(1, 6)]
RADII = (0.6, math.sqrt(2), 3.0)
RAY_IMG = [along(ray(t), 0) for t in RAYT]
CIRC_IMG = [half_circle(r)[0] for r in RADII]
for img in RAY_IMG + CIRC_IMG:
    assert all(abs(w.real) <= K + 1e-6 and -1e-6 <= w.imag <= KP + 1e-6 for w in img)
mid = CIRC_IMG[1]
assert all(abs(w.imag - KP / 2) < 1e-6 for w in mid)
assert abs(mid[0] - complex(-K, KP / 2)) < 1e-6 and abs(mid[-1] - complex(K, KP / 2)) < 1e-6
assert all(abs(img[-1] - 1j * KP) < 0.02 for img in RAY_IMG)

ALT = ("Left: the upper half plane with marked points -2, -1, 1, 2 on the real axis, three half circles around 0 and "
       "five rays from 0. Right: a rectangle with corners at -K, K, K + iK' and -K + iK', with the image curves "
       "inside it: an arc around 0, an arc around the top midpoint, a horizontal segment at half height and curves "
       "from 0 to the top midpoint.")


@figure("n5-conf-schwarz-christoffel", size=(FULL, 1.85), panels=2, share=False, aspect="equal", alt=ALT)
def sc(a, b):
    a.view(-3.6, 3.7, -0.55, 3.45)
    a.axes(-3.5, 3.5, 0, 3.35, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[], yticks=[],
           zero="")
    for r in RADII:
        a.arc((0, 0), r, 0, 180, color="accent", width=0.8)
    for t in RAYT:
        a.segment((0, 0), (3.3 * math.cos(t), 3.3 * math.sin(t)), color="muted", width=0.6)
    for x, lab in ((-2, "-2"), (-1, "-1"), (1, "1"), (2, "2")):
        a.point((x, 0), label=lab, pos="below")
    a.caption = "the half plane $\\mathbb{H}$"
    b.view(-2.1, 2.2, -0.45, 2.5)
    b.polygon([(-K, 0), (K, 0), (K, KP), (-K, KP)], color="ink", width=1.0)
    for img in CIRC_IMG:
        b.curve([(w.real, w.imag) for w in img], color="accent", width=0.8)
    for img in RAY_IMG:
        b.curve([(w.real, w.imag) for w in img], color="muted", width=0.6)
    b.point((-K, 0), label="-K", pos="below")
    b.point((K, 0), label="K", pos="below")
    b.point((K, KP), label="K + iK'", pos="above")
    b.point((-K, KP), label="-K + iK'", pos="above")
    b.caption = "the rectangle"
