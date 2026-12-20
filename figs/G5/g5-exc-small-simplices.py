"""G5, Chapter 7, fig:exc-small-simplices. A singular 2-simplex before and after two barycentric subdivisions.

The standard triangle has vertices (-1, 0), (1, 0) and (0, 1.6). The singular simplex is the smooth map
sigma(x, y) = (x + 0.25 y^2, y + 0.12 sin(pi x)), so its image is a curved triangle. The open cover of the plane is
U = {x < A} and V = {x > -A} with A = 0.42; the two sets overlap in the strip |x| < A. Panel (a) shows the image of
sigma, which meets the complement of U and the complement of V, so sigma is not small. Panel (b) shows the images of
the 36 triangles of Sd^2: those that lie in U are tinted in the accent, and the others lie in V and are tinted grey.
The program checks that sigma is not small, and that each of the 36 images lies in U or in V, on a grid of sample
points in each triangle with a margin.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure, tint

T0 = (np.array([-1.0, 0.0]), np.array([1.0, 0.0]), np.array([0.0, 1.6]))
A = 0.42
MARGIN = 0.02


def sigma(p):
    x, y = p
    return np.array([x + 0.25 * y * y, y + 0.12 * math.sin(math.pi * x)])


def step(tris):
    out = []
    for t in tris:
        g = sum(t) / 3
        for i, j, k in itertools.permutations(range(3)):
            out.append((t[i], (t[i] + t[j]) / 2, g))
    return out


def samples(t, n=12):
    return [sigma((i * t[0] + j * t[1] + (n - i - j) * t[2]) / n) for i in range(n + 1) for j in range(n + 1 - i)]


def side(t):
    xs = [q[0] for q in samples(t)]
    if max(xs) < A - MARGIN:
        return "U"
    if min(xs) > -A + MARGIN:
        return "V"
    return None


def image(t, n=16):
    pts = []
    for i in range(3):
        p, q = t[i], t[(i + 1) % 3]
        pts += [tuple(sigma(p + (q - p) * s / n)) for s in range(n)]
    return pts


SD2 = step(step([T0]))
SIDES = [side(t) for t in SD2]
xs0 = [q[0] for q in samples(T0, 40)]
assert max(xs0) > A and min(xs0) < -A
assert len(SD2) == 36 and all(s is not None for s in SIDES)
assert "U" in SIDES and "V" in SIDES

ALT = ("Two panels. Each shows two overlapping vertical strips U and V, with dashed edges, and a curved triangle that "
       "crosses both edges. In the first panel the curved triangle is one piece and lies neither in U nor in V. In the "
       "second panel it is cut into 36 small curved triangles; those in U are tinted in one colour, and the rest lie "
       "in V and are tinted grey.")

X0, X1, Y0, Y1 = -1.25, 1.75, -0.35, 1.85


def frame(c):
    c.view(X0, X1, Y0 - 0.15, Y1)
    for x in (-A, A):
        c.segment((x, Y0), (x, Y1), color="muted", width=0.6, dash="dashed")
    c.label((-A - 0.05, Y1 - 0.05), "U", pos="left")
    c.label((A + 0.05, Y1 - 0.05), "V", pos="right")
    c.segment((-A, Y0 + 0.05), (A, Y0 + 0.05), color="muted", width=0.6)
    c.label((0, Y0), "U \\cap V", pos="below", size="footnotesize")


@figure("g5-exc-small-simplices", size=(FULL, 2.1), panels=2, alt=ALT)
def plot(a, b):
    frame(a)
    a.polygon(image(T0), fill=tint("accent", 0.15), color="accent", width=1.0)
    a.label(tuple(sigma(np.array([0.0, 0.55]))), "\\sigma", pos="center")
    a.label(((X0 + X1) / 2, Y0 - 0.15), "(a)", pos="below", math=False)
    frame(b)
    for t, s in zip(SD2, SIDES):
        fill = tint("accent", 0.3) if s == "U" else tint("ink", 0.12)
        b.polygon(image(t, 6), fill=fill, color="accent", width=0.4)
    b.polygon(image(T0), color="accent", width=1.0)
    b.label(((X0 + X1) / 2, Y0 - 0.15), "(b)", pos="below", math=False)
