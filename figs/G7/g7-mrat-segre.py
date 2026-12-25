"""G7, Chapter 3, fig:mrat-segre. The two families of lines on the quadric x^2 + y^2 = z^2 + 1.

The lines are (cos a - s z sin a, sin a + s z cos a, z) with s = 1 and s = -1. The program checks that all their points lie on
the quadric, that two lines of one family do not meet, and that the marked lines of different families meet.
"""

import numpy as np

from mhb.figlib import figure, style, tint

H, N = 1.45, 24


def pt(a, s, z):
    return np.array([np.cos(a) - s * z * np.sin(a), np.sin(a) + s * z * np.cos(a), z])


ANG = np.linspace(0, 2 * np.pi, N, endpoint=False)
for s in (1, -1):
    for a in ANG:
        for z in np.linspace(-H, H, 9):
            x, y, _ = pt(a, s, z)
            assert abs(x * x + y * y - z * z - 1) < 1e-12
    for a in ANG[1:]:                      # directions and the difference of base points are independent: no meeting
        d = np.array([pt(a, s, 1) - pt(a, s, 0), pt(0, s, 1) - pt(0, s, 0), pt(a, s, 0) - pt(0, s, 0)])
        assert abs(np.linalg.det(d)) > 1e-3
A0 = np.radians(-30)
assert np.allclose(pt(A0, 1, 0), pt(A0, -1, 0))

ALT = ("A surface with the shape of a cooling tower, with a narrow waist. Straight lines of one family run up to the "
       "left, those of the other family up to the right, and those at the back are pale. Two thick lines, one from "
       "each family, cross at a marked point on the waist.")


@figure("g7-mrat-segre", size=(3.2, 2.9), view=(0, 14), alt=ALT)
def segre(cv):
    eye = np.asarray(cv.camera.eye, float)
    front = lambda q: (q * [1, 1, -1]) @ eye > 0            # the outer side of the surface at q faces the viewer
    for a in ANG:
        for s, col in ((1, "accent"), (-1, "ink")):
            p0, p1 = pt(a, s, -H), pt(a, s, H)
            f0, f1 = (p0 * [1, 1, -1]) @ eye, (p1 * [1, 1, -1]) @ eye
            cut = [0.0, 1.0] if f0 * f1 >= 0 else [0.0, f0 / (f0 - f1), 1.0]
            for u0, u1 in zip(cut, cut[1:]):
                seen = front(p0 + (u0 + u1) / 2 * (p1 - p0))
                q = (4 if seen else -4) * eye
                cv.segment3(p0 + u0 * (p1 - p0) + q, p0 + u1 * (p1 - p0) + q, color=col if seen else tint(col, 0.72),
                            width=0.6 if seen else 0.4)
    for z in (-H, H):
        r, bs = np.hypot(1, z), np.linspace(0, 2 * np.pi, 73)
        ring = np.array([r * np.cos(bs), r * np.sin(bs), z + 0 * bs]).T
        for q0, q1 in zip(ring, ring[1:]):
            seen = z > 0 or front((q0 + q1) / 2)
            cv.segment3(q0, q1, color="ink" if seen else tint("ink", 0.72), width=style.VECTOR)
    near = 8 * cv.camera.eye
    cv.segment3(pt(A0, 1, -H) + near, pt(A0, 1, H) + near, color="accent", width=2.0)
    cv.segment3(pt(A0, -1, -H) + near, pt(A0, -1, H) + near, color="ink", width=2.0)
    cv.point(pt(A0, 1, 0) + near, color="ink", r=2.2)
