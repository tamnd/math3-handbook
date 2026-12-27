"""G16, Chapter 5, fig:momt-so3-orbits. The back halves of three spheres around the origin of so(3)* = R^3.

The spheres are cut by a vertical plane through the origin and seen from 20 degrees above the horizontal plane. The
arcs belong to the rotation around the vertical vector a. The program asserts that the field a x eta is tangent to the
spheres and that omega(X, v) = a . v for the orbit form omega_eta(u, v) = eta . (u x v) / |eta|^2.
"""

import math

import numpy as np

from mhb.figlib import figure, style

EL = math.radians(20)
RADII = ((1.0, "series1"), (0.68, "series2"), (0.36, "series3"))
A = np.array([0.0, 0.0, 1.0])


def flat(p):
    return np.array([p[1], -math.sin(EL) * p[0] + math.cos(EL) * p[2]]).T


def level(r, lat, th):
    return r * np.array([math.cos(lat) * np.cos(th), math.cos(lat) * np.sin(th), math.sin(lat) + 0 * th])


def hidden(q, s):
    """True if the bowl of the radius s covers the point q of the picture."""
    return s > 0 and math.hypot(q[0], q[1] if q[1] > 0 else q[1] / math.cos(EL)) < s


rng = np.random.default_rng(2)
for r, _ in RADII:
    e = rng.normal(size=3)
    e *= r / np.linalg.norm(e)
    X, v = np.cross(A, e), np.cross(rng.normal(size=3), e)
    assert abs(X @ e) < 1e-12
    assert math.isclose(e @ np.cross(X, v) / r**2, A @ v, abs_tol=1e-12)
for (r, _), (s, _) in zip(RADII, RADII[1:]):
    assert s < r * math.cos(EL)      # the smaller sphere does not leave the opening of the larger one

ALT = ("Three spheres with one center, cut by a vertical plane, so that the back halves look like three bowls, one "
       "inside the other: blue, orange and green. On each bowl horizontal arcs with arrows run from right to left. A "
       "vertical arrow from the common center goes up through all bowls and has the label a.")


@figure("g16-momt-so3-orbits", size=(3.0, 2.6), alt=ALT)
def draw(c):
    up, full = np.linspace(0, math.pi, 90), np.linspace(0, 2 * math.pi, 180, endpoint=False)
    cut = lambda r, t: np.stack([r * np.cos(t), r * math.cos(EL) * np.sin(t)], axis=-1)
    for r, col in RADII:
        dome = np.stack([r * np.cos(up), r * np.sin(up)], axis=-1)
        c.region(np.concatenate([dome, cut(r, up + math.pi)]), color=col, k=0.68)
        c.region(cut(r, full), color=col, k=0.88)
        inner = max([s for s, _ in RADII if s < r], default=0)
        for lat in (-50, -25, 0, 25):
            la = math.radians(lat)
            run = []
            for q in list(flat(level(r, la, np.linspace(math.pi / 2, 1.5 * math.pi, 361)))) + [None]:
                if q is not None and not hidden(q, inner):
                    run.append(q)
                    continue
                if len(run) > 1:
                    c.path(run[::4] + run[-1:], color=col, width=style.VECTOR)
                run = []
            tip = flat(level(r, la, np.linspace(1.29 * math.pi, 1.36 * math.pi, 6)))
            assert not any(hidden(q, inner) for q in tip)
            c.path(tip, color=col, width=style.VECTOR, arrow="->")
        c.path(dome, color=col, width=1.1)
        c.path(cut(r, full), color=col, width=1.1, closed=True)
    c.path([(0, 0), (0, 1.28)], color="ink", width=1.1, arrow="->")
    c.point((0, 0), color="ink", r=1.8)
    c.label((0, 1.25), "a", pos="right")
