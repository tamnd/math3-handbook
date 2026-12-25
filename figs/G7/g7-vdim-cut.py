"""G7, Chapter 4, fig:vdim-cut. The unit sphere cut by surfaces of degree 1, 2 and 3.

The equations are z = 3/10, z^2 = 1/4 and 4z^3 - 3z = (4x^3 - 3x)/2. For z = cos a the left side of the last one is
cos 3a, so for each x there are three real values of z. The program computes the points (x, y, z) from x and z with
y^2 = 1 - x^2 - z^2 and checks the equations.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

CH = lambda t: 4 * t**3 - 3 * t


def level(h):
    a = np.linspace(0, 2 * np.pi, 121)
    r = np.sqrt(1 - h * h)
    return np.column_stack([r * np.cos(a), r * np.sin(a), 0 * a + h])


def branch(k):
    x = np.cos(np.linspace(0, np.pi, 4001))
    z = np.cos((np.arccos(CH(x) / 2) + 2 * np.pi * k) / 3)
    ok = np.flatnonzero(x * x + z * z <= 1)
    assert np.all(np.diff(ok) == 1)                       # one closed curve for each branch
    x, z = x[ok], z[ok]
    y = np.sqrt(1 - x * x - z * z)
    pts = np.vstack([np.column_stack([x, y, z]), np.column_stack([x, -y, z])[::-1]])
    step = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    s = np.concatenate([[0], np.cumsum(step)])
    want = np.linspace(0, s[-1], 141)
    return pts[[int(np.argmin(abs(s - w))) for w in want]]


CUBIC = [branch(k) for k in range(3)]
for p in CUBIC:
    assert np.allclose((p**2).sum(axis=1), 1) and np.allclose(CH(p[:, 2]), CH(p[:, 0]) / 2)
CURVES = [[level(0.3)], [level(0.5), level(-0.5)], CUBIC]

ALT = ("Three spheres. On the first there is one horizontal circle, on the second there are two, and on the third there are "
       "three curves that are bent. The parts on the far side are dashed.")


@figure("g7-vdim-cut", size=(WIDE * 0.95, 1.7), panels=3, view=(-65, 20), alt=ALT)
def cut(*cs):
    a = np.linspace(0, 2 * np.pi, 120, endpoint=False)
    for c, curves, name in zip(cs, CURVES, (r"\deg f = 1", r"\deg f = 2", r"\deg f = 3")):
        e = c.camera.eye / np.linalg.norm(c.camera.eye)
        u = np.cross([0, 0, 1], e)
        u /= np.linalg.norm(u)
        v = np.cross(e, u)
        rim = [np.cos(t) * u + np.sin(t) * v for t in a]
        c.region(rim, color="muted", k=0.86)
        c.path(rim, color="muted", width=style.CONSTR, closed=True)
        for p in curves:
            front = p @ e > -1e-9
            cutat = [0] + [i for i in range(1, len(p)) if front[i] != front[i - 1]] + [len(p) - 1]
            for i, j in zip(cutat, cutat[1:]):
                f = front[(i + j) // 2]
                if j > i:
                    c.path(p[i:j + 1], color="accent", width=style.CURVE if f else 0.7,
                           dash="solid" if f else "dashed")
        c.label(-1.12 * v, name, pos="below", size="footnotesize", gap=2)
