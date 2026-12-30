"""F11, Chapter 11, fig:sipr-order-four. The type of groups of order 4 as a 1-type.

Two tinted regions, the two components of Group_4. In the left one a point Z/4 with one loop, in the right one a
point V_4 with five loops. The loops are dashed petals, since they are paths. Their numbers are the automorphisms of
the group other than the identity: Aut(Z/4) has 2 elements and Aut(V_4) = S_3 has 6. No path joins the regions.

The program computes the two automorphism groups from the tables of the groups, checks the numbers of loops against
them, and checks that the petals stay inside their regions and leave room below each point for its name.
"""

from itertools import permutations

import numpy as np

from mhb.figlib import figure

Z4 = [[(a + b) % 4 for b in range(4)] for a in range(4)]
V4 = [[a ^ b for b in range(4)] for a in range(4)]


def automorphisms(t):
    return [s for s in permutations(range(4))
            if all(s[t[a][b]] == t[s[a]][s[b]] for a in range(4) for b in range(4))]


assert len(automorphisms(Z4)) == 2 and len(automorphisms(V4)) == 6

W, H = 4.25, 1.9
M = 3                                            # a petal spans 180 / M degrees
SPAN = 90 / M
COMPONENTS = [                                  # centre of the region, its half axes, the point, its name, the loops
    (np.array([1.0, 0.95]), (0.72, 0.78), np.array([1.0, 0.72]), r"\mathbb{Z}/4", [90]),
    (np.array([3.0, 0.95]), (1.05, 0.85), np.array([3.0, 0.88]), r"V_4", [90, 30, 150, -25, 205]),
]
L = 0.58
for (_, _, _, _, dirs), table in zip(COMPONENTS, (Z4, V4)):
    assert len(dirs) == len(automorphisms(table)) - 1


def petal(o, phi):
    th = np.radians(np.linspace(phi - SPAN, phi + SPAN, 61))
    r = L * np.cos(M * (th - np.radians(phi)))
    return o + np.stack([r * np.cos(th), r * np.sin(th)], axis=1)


def inside(p, centre, axes, room=0.08):
    return ((p[:, 0] - centre[0]) / (axes[0] - room)) ** 2 + ((p[:, 1] - centre[1]) / (axes[1] - room)) ** 2 < 1


for centre, axes, o, _, dirs in COMPONENTS:
    assert inside(np.array([o - [0, 0.25]]), centre, axes).all()
    for phi in dirs:
        pts = petal(o, phi)
        assert inside(pts, centre, axes).all(), phi
        assert all(not (240 <= (a % 360) <= 300) for a in (phi - SPAN + 1, phi + SPAN - 1)), phi
assert COMPONENTS[0][0][0] + COMPONENTS[0][1][0] < COMPONENTS[1][0][0] - COMPONENTS[1][1][0]

ALT = ("Two separate shaded regions. The left region holds a point labeled Z/4 with one dashed loop. The right region "
       "holds a point labeled V4 with five dashed loops around it. No line joins the two regions.")


@figure("f11-sipr-order-four", size=(W, H), alt=ALT)
def order_four(c):
    c.view(0, W, 0, H)
    t = np.linspace(0, 2 * np.pi, 145)
    for centre, (a, b), o, name, dirs in COMPONENTS:
        c.region(np.stack([centre[0] + a * np.cos(t), centre[1] + b * np.sin(t)], axis=1)[:-1], color="series3",
                 edge="muted", width=0.5)
        for phi in dirs:
            c.path(petal(o, phi), color="series2", width=0.8, dash="dashed")
        c.point(o, r=1.6, label=name, pos="below", size="footnotesize", gap=5.5)
