"""G13, Chapter 11, fig:flm-conic. The antipodal map and a reflection on the sphere of complex numbers."""

from math import cos, pi, radians, sin

import numpy as np
from mhb.figlib import figure
from mhb.figlib.space import Camera

VIEW = (-60.0, 20.0)
EYE = Camera(*VIEW).eye


def sphere(c):
    """The point of the sphere for the complex number c; the point at infinity is (0, 0, 1)."""
    n = abs(c) ** 2 + 1
    return np.array([2 * c.real / n, 2 * c.imag / n, (abs(c) ** 2 - 1) / n])


NUMBERS = [0.35 - 0.75j, 1.7 - 1.1j, -0.9 - 0.8j]
for z in NUMBERS:
    assert np.allclose(sphere(-1 / z.conjugate()), -sphere(z))                     # the antipodal map
    assert np.allclose(sphere(z.conjugate()), sphere(z) * np.array([1, -1, 1]))      # a reflection
    assert abs(-1 / z.conjugate() - z) > 0.1
assert all(abs(sphere(complex(x))[1]) < 1e-12 for x in (-2, -0.3, 0, 1, 5))          # the real numbers: a circle
ALT = ("Two spheres. Left, three pairs of opposite points, each pair joined by a dashed line through the centre. Right, a heavy circle "
       "on the sphere, and three pairs of points that are mirror images in the plane of the circle, joined by dashed lines.")


def ring(c, f, **kw):
    """A circle on the sphere: solid on the side of the eye, thin and dashed on the other side."""
    pts = [np.array(f(2 * pi * i / 180)) for i in range(181)]
    run = [pts[0]]
    for p, q in zip(pts, pts[1:], strict=False):
        run.append(q)
        if (p @ EYE > 0) != (q @ EYE > 0) or q is pts[-1]:
            front = run[len(run) // 2] @ EYE > 0
            c.path(run, dash="solid" if front else "dashed", **(kw if front else kw | {"width": kw["width"] * 0.6}))
            run = [q]


@figure("g13-flm-conic", size=(4.3, 2.2), panels=2, view=VIEW, alt=ALT)
def conic(a, b):
    for c, image in ((a, lambda z: -1 / z.conjugate()), (b, lambda z: z.conjugate())):
        c.region([(cos(radians(t)), sin(radians(t))) for t in range(0, 360, 3)], color="accent", k=0.9)
        c.circle((0, 0), 1, color="muted", width=0.9)
        for z in NUMBERS:
            p, q = sphere(z), sphere(image(z))
            c.path([p, q], color="muted", width=0.6, dash="dashed")
            for r in (p, q):
                c.point(r, color="ink", hollow=r @ EYE < 0, r=2.1)
    ring(a, lambda t: (cos(t), sin(t), 0), color="muted", width=0.6)
    a.point((0, 0, 0), color="muted", r=1.4)
    ring(b, lambda t: (cos(t), 0, sin(t)), color="accent", width=2.0)
