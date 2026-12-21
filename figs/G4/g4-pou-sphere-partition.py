"""G4, Chapter 4, fig:pou-sphere-partition.

Two panels, each the unit sphere seen from the azimuth -60 degrees and the elevation 18 degrees. Each face of the grid
is coloured by the value of a function at its centre, from white (0) to the full series colour (1). (a) The function
psi_S(x, y, z) = h(2z + 1) of eq:pou-sphere-partition, which is 0 for z <= -1/2 and 1 for z >= 0. (b) The function
psi_N = 1 - psi_S = h(-2z). The circles z = -1/2 and z = 0, where the functions stop being constant, are drawn, and
the north pole N is marked; the label S sits at the south pole, which is hidden behind the sphere.

The program checks that psi_S + psi_N = 1 on a grid, that psi_S vanishes on the cap z <= -1/2 and psi_N on the upper
hemisphere z >= 0, so that the supports miss S and N.
"""

import math

import numpy as np

from g4kit import Scene, grid, sphere
from mhb.figlib import FULL, figure
from mhb.figlib.style import hexof


def flat(t):
    return math.exp(-1 / t) if t > 0 else 0.0


def h(t):
    return flat(t) / (flat(t) + flat(1 - t))


def psi_s(z):
    return h(2 * z + 1)


def psi_n(z):
    return h(-2 * z)


ZS = np.linspace(-1, 1, 401)
assert all(abs(psi_s(z) + psi_n(z) - 1) < 1e-15 for z in ZS)
assert all(psi_s(z) == 0 for z in ZS if z <= -0.5) and all(psi_n(z) == 0 for z in ZS if z >= 0)
assert psi_s(-1) == 0 and psi_n(1) == 0

S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 48, 36)


def mix(name, v, shade):
    """The colour of the value v in [0, 1]: from a pale tint to the full colour, a little lighter where the face
    turns to the light (shade near 1)."""
    c = hexof(name)
    rgb = [int(c[i:i + 2], 16) for i in (0, 2, 4)]
    out = [round(255 + (x - 255) * (0.1 + 0.9 * v) * (1 - 0.3 * shade)) for x in rgb]
    return "#" + "".join(f"{x:02X}" for x in out)


def faces(scene, f, name):
    """The faces of the grid S on the near side of the sphere (the far ones are hidden), each filled with the colour
    of f at its centre, in the depth order of the scene."""
    for i in range(S.shape[0] - 1):
        for j in range(S.shape[1] - 1):
            q = np.array([S[i, j], S[i + 1, j], S[i + 1, j + 1], S[i, j + 1]])
            if scene.depth(q.mean(axis=0)) < scene.depth(np.zeros(3)) - 0.1:
                continue  # a face on the far side of the sphere is hidden
            n = np.cross(q[2] - q[0], q[3] - q[1])
            shade = abs(float(n @ scene.light)) / max(float(np.linalg.norm(n)), 1e-12)
            col = mix(name, f(float(q[:, 2].mean())), shade)
            scene.items.append((scene.depth(q.mean(axis=0)), "face", (q, col, col, 0.05, None)))


def circle(z):
    r = math.sqrt(1 - z * z)
    return [(r * math.cos(t), r * math.sin(t), z) for t in np.linspace(0, 2 * math.pi, 73)]


N, SP = np.array([0, 0, 1.0]), np.array([0, 0, -1.0])
ALT = ("Two spheres. On the left the sphere is white on a cap about the south pole, below the circle at height "
       "minus one half, shades to full colour between that circle and the equator, and is fully coloured on the "
       "upper hemisphere. On the right the colours are reversed: full colour on the lower cap and white on the "
       "upper hemisphere. The poles N and S are marked on both.")


def front(scene, pts):
    """The arc of the closed curve pts (last point = first) on the near side of the sphere, the part the eye
    sees."""
    d0 = scene.depth(np.zeros(3))
    ring = list(pts[:-1])
    k = int(np.argmin([scene.depth(p) for p in ring]))
    ring = ring[k:] + ring[:k]
    return [p for p in ring if scene.depth(p) > d0]


@figure("g4-pou-sphere-partition", size=(FULL, 2.5), panels=2, view=(-60, 18), alt=ALT)
def sphere_partition(a, b):
    for ax, f, name, lab in ((a, psi_s, "series1", r"\psi_S"), (b, psi_n, "series2", r"\psi_N")):
        s = Scene(ax)
        faces(s, f, name)
        for z in (-0.5, 0.0):
            s.curve(front(s, circle(z * 1.004)), color="ink", width=0.5, bias=0.2)
        s.dot(N * 1.01, r=0.035)
        s.draw()
        ax.label(N, "N", pos="above", halo=True)
        ax.label(SP, "S", pos="below")
        ax.label((0, 0, 1.25), lab, pos="above right", color=name)
