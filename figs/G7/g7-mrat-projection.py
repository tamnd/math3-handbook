"""G7, Chapter 3, fig:mrat-projection. A sphere projected from its highest point p to a horizontal plane.

The sphere is x^2 + y^2 + z^2 = 1, p = (0, 0, 1), and the plane is z = -1. The program computes the second point of the
line through p and u, and checks that it lies on the sphere and on the line.
"""

import numpy as np

from mhb.figlib import figure, style

TOP = np.array([0.0, 0.0, 1.0])
U = np.array([0.6, 2.6, -1.0])


def rho(u):
    v = u - TOP                              # |p + s v| = 1 for s = -2 p.v / v.v
    return TOP - 2 * TOP @ v / (v @ v) * v


R = rho(U)
assert abs(R @ R - 1) < 1e-12 and np.allclose(np.cross(R - TOP, U - TOP), 0) and abs(R[2] - 1) > 0.1

ALT = ("A sphere that stands on a plane. From its highest point p a line goes down through a second point rho(u) of the "
       "sphere to a point u of the plane.")


@figure("g7-mrat-projection", size=(3.3, 2.4), view=(20, 16), alt=ALT)
def projection(cv):
    a, b = 1.6, 3.1
    cv.polygon3([(-a, -b + 0.7, -1), (a, -b + 0.7, -1), (a, b, -1), (-a, b, -1)], fill="muted", k=0.86, opacity=1,
                edge="muted")
    th, ph = np.linspace(0, np.pi, 19), np.linspace(0, 2 * np.pi, 25)
    s = lambda t, f: np.array([np.sin(t) * np.cos(f), np.sin(t) * np.sin(f), np.cos(t)])
    for t0, t1 in zip(th, th[1:]):
        for f0, f1 in zip(ph, ph[1:]):
            c = [s(t0, f0), s(t1, f0), s(t1, f1), s(t0, f1)]
            if t0 < 1e-9:
                c = [c[0], c[1], c[2]]
            elif t1 > np.pi - 1e-9:
                c = [c[0], c[1], c[3]]
            cv.polygon3(c, fill="accent", k=0.78, opacity=0.75, edge="accent", width=0.12)
    near = 0.08 * cv.camera.eye
    cv.segment3(TOP + near, R + near, color="ink", width=style.CTRL, dash="dashed")
    cv.segment3(R + near, U + near, color="ink", width=style.VECTOR)
    cv.point(TOP + near, "p", pos="above")
    cv.point(R + near, r"\rho(u)", pos="above right", gap=10)
    cv.point(U + near, "u", pos="right")
