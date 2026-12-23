"""N20, Chapter 3, fig:arco-shadow. The unit cube in three positions and its shadow on the floor, with vertical light.

The light runs along an edge, along the diagonal of a face and along the diagonal of the cube. The program turns the cube,
projects its corners, computes the convex hull of the projections and finds the areas 1, sqrt(2) and sqrt(3). It compares each
of them with half the sum of |normal . light| over the six faces.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

HEIGHT = 1.75
CORNERS = [np.array([i & 1, i >> 1 & 1, i >> 2 & 1]) - 0.5 for i in range(8)]
FACES = [(a, s) for a in range(3) for s in (-0.5, 0.5)]


def frame(d, turn):
    """The rotation that takes the unit vector d to the vertical, followed by a turn around the vertical."""
    d = np.array(d, float) / np.linalg.norm(d)
    a = np.array([1.0, -1, 0]) if abs(d[0]) > 1e-9 else np.array([1.0, 0, 0])
    a /= np.linalg.norm(a)
    b = np.cross(d, a)
    m = np.array([a, b, d])
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]) @ m


def hull(points):
    p = sorted({(round(float(x), 9), round(float(y), 9)) for x, y in points})

    def half(q):
        out = []
        for z in q:
            while len(out) > 1 and ((out[-1][0] - out[-2][0]) * (z[1] - out[-2][1])
                                    - (out[-1][1] - out[-2][1]) * (z[0] - out[-2][0])) <= 1e-9:
                out.pop()
            out.append(z)
        return out[:-1]
    return half(p) + half(p[::-1])


def area(p):
    return sum(p[i - 1][0] * p[i][1] - p[i - 1][1] * p[i][0] for i in range(len(p))) / 2


CASES = []
for d, turn, value in (((0, 0, 1), 0, 1), ((1, 1, 0), 320, 2), ((1, 1, 1), 75, 3)):
    m = frame(d, turn)
    assert np.allclose(m @ m.T, np.eye(3)) and math.isclose(np.linalg.det(m), 1)
    shadow = hull([(m @ c)[:2] for c in CORNERS])
    assert math.isclose(area(shadow), math.sqrt(value), rel_tol=1e-7)
    assert math.isclose(sum(abs(m[2, a]) for a, _ in FACES) / 2, math.sqrt(value))
    CASES.append((m, shadow))
ALT = ("Three panels. In each a cube floats over a floor and has a gray shadow under it, with dashed vertical lines from the "
       "corners. (a) The cube stands upright, and the shadow is a square. (b) The cube stands on an edge, and the shadow is a "
       "longer rectangle. (c) The cube stands on a corner, and the shadow is a regular hexagon.")


@figure("n20-arco-shadow", size=(FULL * 0.95, 2.6), panels=3, view=(-62, 24), alt=ALT)
def draw(*panels):
    names = ("1", r"\sqrt{2}", r"\sqrt{3}")
    up = np.array([0, 0, HEIGHT])
    for canvas, (m, shadow), name, shift in zip(panels, CASES, names, (0, 0, -0.33)):
        canvas.polygon3([(*p, 0) for p in shadow], fill="ink", k=0.75, opacity=1.0, edge="muted", width=0.6)
        for a, s in FACES:
            b, c = (a + 1) % 3, (a + 2) % 3
            face = []
            for x, y in ((-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)):
                v = np.zeros(3)
                v[a], v[b], v[c] = s, x, y
                face.append(m @ v + up)
            normal = m[:, a] * np.sign(s)
            if normal @ canvas.camera.eye > 0:
                light = float(normal @ np.array([-0.35, -0.5, 0.79]))
                canvas.polygon3(face, fill="accent", k=round(0.5 + 0.35 * max(light, 0), 3), opacity=1.0, edge="ink", width=0.8)
        for p in shadow:
            low = min((m @ c + up)[2] for c in CORNERS if np.allclose((m @ c)[:2], p, atol=1e-6))
            canvas.segment3((*p, 0), (*p, low), color="muted", width=0.5, dash="dashed")
        canvas.label(np.array([*np.mean(shadow, axis=0), 0]) + shift * canvas.camera.right, name, pos="center")
