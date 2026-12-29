"""G26, Chapter 12, fig:vltn-tetrahedron. The two tetrahedra of ex:vltn-hilbert-pair.

Panel (a): T = conv{0, e1, e2, e3}. Panel (b): O = conv{0, e1, e1 + e2, e1 + e2 + e3}, the points with
1 >= x1 >= x2 >= x3 >= 0. The program computes the angle between the two facets at each edge, from the outer
normals, and checks: T has three angles pi/2 and three angles arccos(1/sqrt(3)); O has the angles pi/4, pi/4, pi/3,
pi/2, pi/2, pi/2. Both have the volume 1/6. The view (-35, 20) sees no facet of T or O edge-on: the program
checks that each unit facet normal makes |cos| > 0.3 with the direction to the eye.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure

E1, E2, E3 = np.eye(3)
TV = [np.zeros(3), E1, E2, E3]
OV = [np.zeros(3), E1, E1 + E2, E1 + E2 + E3]


def volume(v):
    return abs(np.linalg.det(np.array([v[1] - v[0], v[2] - v[0], v[3] - v[0]]))) / 6


def angles(v):
    """The angle inside the tetrahedron at each of its six edges."""
    out = []
    for i, j in itertools.combinations(range(4), 2):
        k, m = [x for x in range(4) if x not in (i, j)]
        normals = []
        for opp, other in ((k, m), (m, k)):
            # the facet through i, j and `other`; its outer normal points away from `opp`
            n = np.cross(v[j] - v[i], v[other] - v[i])
            if np.dot(n, v[opp] - v[i]) > 0:
                n = -n
            normals.append(n / np.linalg.norm(n))
        out.append(math.pi - math.acos(float(np.clip(np.dot(*normals), -1, 1))))
    return sorted(out)


PHI = math.acos(1 / math.sqrt(3))
assert all(math.isclose(a, b) for a, b in zip(angles(TV), sorted([math.pi / 2] * 3 + [PHI] * 3)))
assert all(math.isclose(a, b) for a, b in
           zip(angles(OV), sorted([math.pi / 4] * 2 + [math.pi / 3] + [math.pi / 2] * 3)))
assert math.isclose(volume(TV), 1 / 6) and math.isclose(volume(OV), 1 / 6)

VIEW = (-35.0, 20.0)
AZ, EL = math.radians(VIEW[0]), math.radians(VIEW[1])
EYE = np.array([math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL)])  # as in mhb.figlib.space


def facet_normals(v):
    for f in itertools.combinations(range(4), 3):
        n = np.cross(v[f[1]] - v[f[0]], v[f[2]] - v[f[0]])
        yield n / np.linalg.norm(n)


assert all(abs(float(n @ EYE)) > 0.3 for v in (TV, OV) for n in facet_normals(v))

ALT = ("Two tetrahedra drawn in space with lightly tinted faces. Left: the corner tetrahedron with the vertices 0, e1, e2 "
       "and e3, three right angles at 0. Right: the tetrahedron with the vertices 0, e1, e1 + e2 and e1 + e2 + e3, "
       "a path of three edges along the axes, one after the other.")


def draw(ax, v, names, where):
    for f in itertools.combinations(range(4), 3):
        ax.polygon3([v[i] for i in f], fill="accent", k=0.85, opacity=0.45, edge="ink", width=0.8)
    for p, nm, pos in zip(v, names, where):
        ax.point(p, nm, pos=pos, size="footnotesize")


@figure("g26-vltn-tetrahedron", size=(FULL, 2.3), panels=2, share=True, view=VIEW, alt=ALT)
def tetrafig(a, b):
    draw(a, TV, ["0", "e_1", "e_2", "e_3"], ["left", "below left", "right", "above"])
    draw(b, OV, ["0", "e_1", "e_1 + e_2", "e_1 + e_2 + e_3"], ["left", "below left", "right", "above"])
