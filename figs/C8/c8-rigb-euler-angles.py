"""C8, Chapter 6, fig:rigb-euler-angles. The Euler angles phi = 50, theta = 40, psi = 60 degrees.

R = R(e_3, phi) R(e_1, theta) R(e_3, psi). The line of nodes is n = R(e_3, phi) e_1. The program asserts that n lies in
the horizontal plane and in the plane of R e_1 and R e_2, that the angles from e_1 to n, from e_3 to R e_3 and from n to
R e_1 are phi, theta and psi, and that R e_3 is the vector of eq:rigb-axis.
"""

import math

import numpy as np
from rigbkit import DEG, euler_rotation, rot

from mhb.figlib import figure, style

PHI, THETA, PSI = 50 * DEG, 40 * DEG, 60 * DEG
R = euler_rotation(PHI, THETA, PSI)
S = rot(3, PHI) @ rot(1, THETA)
E = np.eye(3)
NODE = rot(3, PHI) @ E[0]
assert abs(NODE[2]) < 1e-12 and abs(NODE @ R[:, 2]) < 1e-12
assert abs(E[0] @ NODE - math.cos(PHI)) < 1e-12 and abs(E[2] @ R[:, 2] - math.cos(THETA)) < 1e-12
assert abs(NODE @ R[:, 0] - math.cos(PSI)) < 1e-12
assert np.allclose(R[:, 2], (math.sin(THETA) * math.sin(PHI), -math.sin(THETA) * math.cos(PHI), math.cos(THETA)))

ALT = ("A horizontal disk with the vertical axis e_3 and a second disk tilted by 40 degrees with the axis R e_3. They meet "
       "in a dashed line. The arc phi of 50 degrees goes from e_1 to this line in the horizontal disk. The arc theta goes "
       "from e_3 to R e_3. The arc psi of 60 degrees goes from the line to R e_1 in the tilted disk.")


def arc(M, r, a0, a1, n=40):
    return [M @ (r * np.array([math.cos(a), math.sin(a), 0])) for a in np.linspace(a0, a1, n + 1)]


@figure("c8-rigb-euler-angles", size=(3.6, 3.0), view=(12, 24), alt=ALT)
def euler(c):
    o = np.zeros(3)
    ring = arc(E, 1, 0, 2 * math.pi, 160)[:-1]
    c.polygon3(ring, fill="ink", k=0.9, opacity=0.7, edge="muted", width=style.CONSTR)
    c.polygon3([S @ p for p in ring], fill="accent", k=0.82, opacity=0.7, edge="accent", width=style.CONSTR)
    c.segment3(-1.25 * NODE, 1.3 * NODE, color="ink", width=style.VECTOR, dash="dashed")
    c.arrow3(o, 1.3 * E[0], color="ink", label=r"\mathbf{e}_1", pos="left")
    c.arrow3(o, 1.3 * E[2], color="ink", label=r"\mathbf{e}_3", pos="above")
    c.arrow3(o, 1.3 * R[:, 0], color="accent", width=1.2, label=r"R\mathbf{e}_1", pos="right")
    c.arrow3(o, 1.3 * R[:, 2], color="accent", width=1.2, label=r"R\mathbf{e}_3", pos="above left")
    V = np.column_stack([E[2], np.cross(NODE, E[2]), NODE])
    for pts, name, col, pos in ((arc(E, 0.62, 0, PHI), r"\varphi", "ink", "below"),
                                (arc(V, 0.75, 0, THETA), r"\theta", "ink", "below"),
                                (arc(S, 0.5, 0, PSI), r"\psi", "accent", "right")):
        for p, q in zip(pts[:-2], pts[1:-1]):
            c.segment3(p, q, color=col, width=style.VECTOR)
        c.segment3(pts[-2], pts[-1], color=col, width=style.VECTOR, arrow=True)
        c.label(pts[len(pts) // 2], name, pos=pos, color=col, gap=3)
