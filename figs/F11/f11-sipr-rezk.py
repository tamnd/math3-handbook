"""F11, Chapter 11, fig:sipr-rezk. The precategory BG for G = Z/3 and its Rezk completion.

On the left, the one object of BG with three solid loops, the morphisms 0, 1, 2 of BG, which are all isomorphisms.
Its type of objects is the unit type, so it has no loop other than refl. On the right, the object I(star) of the
completion with three dashed loops, the paths isotoid(0) = refl, isotoid(1) and isotoid(2). An arrow I goes from the
left to the right. Solid arrows are isomorphisms and dashed curves are paths, as in the other figures of the chapter.

The program checks that each element of Z/3 has an inverse, so each morphism of BG is an isomorphism, that there
are as many dashed loops as isomorphisms, and that the loops and their labels stay inside the frame.
"""

import numpy as np

from mhb.figlib import figure
from mhb.figlib.tikz import text_size

CM = 1 / 2.54
G = range(3)
assert all(any((g + h) % 3 == 0 for h in G) for g in G)

W, H = 4.5, 1.9
LEFT, RIGHT = np.array([0.95, 0.85]), np.array([3.25, 0.85])
DIRS = [90, 210, 330]
assert len(DIRS) == len(G)


def petal(o, phi, length, r0, m=2):
    """A loop at o in the direction phi, cut where it comes within r0 of o."""
    span = 90 / m
    th = np.radians(np.linspace(phi - span, phi + span, 121))
    r = length * np.cos(m * (th - np.radians(phi)))
    pts = o + np.stack([r * np.cos(th), r * np.sin(th)], axis=1)
    return pts[r > r0]


R_LEFT = 0.08
R_RIGHT = text_size(r"I(\star)", "footnotesize")[0] * CM / 2 + 0.04
ISOS = [petal(LEFT, phi, 0.55, R_LEFT) for phi in DIRS]
PATHS = [petal(RIGHT, phi, 0.7, R_RIGHT) for phi in DIRS]
WIDE = text_size(r"\mathrm{isotoid}(0)", "scriptsize")[0] * CM
for pts in ISOS + PATHS:
    assert len(pts) > 40 and pts[:, 1].min() > 0.2 and pts[:, 1].max() < H - 0.2
TIP_R = RIGHT + 0.7 * np.array([np.cos(np.radians(330)), np.sin(np.radians(330))])
TIP_L = RIGHT + 0.7 * np.array([np.cos(np.radians(210)), np.sin(np.radians(210))])
assert TIP_R[0] + 0.03 + WIDE < W and TIP_L[0] - 0.03 - WIDE > LEFT[0] + 0.55 + 0.25
A0, A1 = LEFT + np.array([0.75, 0]), RIGHT - np.array([0.62, 0])
assert A1[0] - A0[0] > 0.3

ALT = ("On the left, a star with three solid loops labeled 0, 1 and 2, pointing up, down left and down right. An arrow "
       "labeled I goes to the right, to the object I of star, which has three dashed loops labeled isotoid 0, isotoid "
       "1 and isotoid 2 in the same directions.")


@figure("f11-sipr-rezk", size=(W, H), alt=ALT)
def rezk(c):
    c.view(0, W, 0, H)
    c.label(LEFT, r"\star", pos="center", size="footnotesize")
    c.label(RIGHT, r"I(\star)", pos="center", size="footnotesize")
    for g, (phi, pts) in enumerate(zip(DIRS, ISOS)):
        c.path(pts, color="series1", width=0.8, arrow="->")
        tip = LEFT + 0.55 * np.array([np.cos(np.radians(phi)), np.sin(np.radians(phi))])
        c.label(tip, str(g), pos=phi, size="scriptsize", color="series1")
    for g, (phi, pts) in enumerate(zip(DIRS, PATHS)):
        c.path(pts, color="series2", width=0.8, dash="dashed")
        tip = RIGHT + 0.7 * np.array([np.cos(np.radians(phi)), np.sin(np.radians(phi))])
        c.label(tip, rf"\mathrm{{isotoid}}({g})", pos=phi, size="scriptsize", color="series2")
    c.path([A0, A1], color="ink", width=0.8, arrow="->")
    c.label((A0 + A1) / 2 + np.array([0, 0.03]), "I", pos="above", size="scriptsize")
