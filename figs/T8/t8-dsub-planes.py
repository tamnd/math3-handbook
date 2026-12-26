"""T8, Chapter 9, fig:dsub-planes. The integer points u with |u| <= 60 and |u| |L_1 L_2 L_3(u)| < 1.

The forms are x + √2y + √3z, x + √2y - √3z and x - √2y - √3z. The program finds the points with numpy and checks
the numbers of the caption: 24 points, 20 of them in the coordinate planes, and ±(1, -35, 28), ±(1, 35, -28).
"""

from math import sqrt

import numpy as np

from mhb.figlib import figure

B = 60
r = np.arange(-B, B + 1, dtype=float)
X, Y, Z = np.meshgrid(r, r, r, indexing="ij")
A = X + sqrt(2) * Y
PROD = (A + sqrt(3) * Z) * (A - sqrt(3) * Z) * (X - sqrt(2) * Y - sqrt(3) * Z)
SIZE = np.maximum(np.maximum(abs(X), abs(Y)), abs(Z))
MASK = (SIZE * abs(PROD) < 1) & (SIZE > 0)
PTS = [tuple(int(v) for v in p) for p in np.argwhere(MASK) - B]
assert len(PTS) == 24
ON = [p for p in PTS if 0 in p]
OFF = sorted(p for p in PTS if 0 not in p)
assert len(ON) == 20 and OFF == [(-1, -35, 28), (-1, 35, -28), (1, -35, 28), (1, 35, -28)]
assert sum(p[0] == 0 for p in ON) == 4 and sum(p[1] == 0 for p in ON) == 6 and sum(p[2] == 0 for p in ON) == 10
assert abs((1 + sqrt(2) * -35 + sqrt(3) * 28)) < 0.02

ALT = ("A box in space with the three coordinate planes drawn as grey squares through the origin, from -60 to 60. "
       "Twenty dots lie on these planes, most of them near the origin and some far out along lines in the planes. "
       "Two dashed lines through the origin, off the planes, carry the four other dots, at plus or minus "
       "(1, -35, 28) and (1, 35, -28).")


@figure("t8-dsub-planes", size=(4.5, 3.4), view=(-50, 20), alt=ALT)
def plot(c):
    L = B
    c.polygon3([(-L, -L, 0), (L, -L, 0), (L, L, 0), (-L, L, 0)], fill="muted", k=0.9, opacity=0.5)
    c.polygon3([(-L, 0, -L), (L, 0, -L), (L, 0, L), (-L, 0, L)], fill="muted", k=0.9, opacity=0.5)
    c.polygon3([(0, -L, -L), (0, L, -L), (0, L, L), (0, -L, L)], fill="muted", k=0.9, opacity=0.5)
    for d in ((1, -35, 28), (1, 35, -28)):
        t = L / 35
        c.segment3([-t * v for v in d], [t * v for v in d], color="accent", width=0.8, dash="dashed")
    for p in ON:
        c.point(p, color="ink", r=1.3)
    for p in OFF:
        c.point(p, color="accent", r=1.6)
    c.label((1, -35, 28), "(1, -35, 28)", pos="above", size="footnotesize", halo=True)
    c.label((1, 35, -28), "(1, 35, -28)", pos="below", size="footnotesize", halo=True)
    c.label((L, 0, 0), "x", pos="below")
    c.label((0, L, 0), "y", pos="right")
    c.label((0, 0, L), "z", pos="above")
