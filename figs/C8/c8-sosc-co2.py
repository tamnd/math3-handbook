"""C8, Chapter 4, fig:sosc-co2. The three modes of the model of carbon dioxide on a line.

T_0 = diag(1, 3/4, 1), U_0 = [[1, -1, 0], [-1, 2, -1], [0, -1, 1]]. The arrows are the shapes with s . T_0 s = 1, times
one common factor. The program asserts lambda = 0, 1, 11/3, exactly one zero, the ratio 1.914854 of the frequencies,
and that the center of mass rests in the modes 2 and 3.
"""

import numpy as np
from sosckit import modes

from mhb.figlib import figure, style
from mhb.figlib.tikz import tint

T = np.diag([1, 0.75, 1])
LAM, S = modes(T, [[1, -1, 0], [-1, 2, -1], [0, -1, 1]])
assert np.max(np.abs(LAM - [0, 1, 11 / 3])) < 1e-12 and np.sum(np.abs(LAM) < 1e-9) == 1
assert abs(np.sqrt(LAM[2] / LAM[1]) - 1.914854) < 5e-7
assert np.max(np.abs(S[1:] @ T @ np.ones(3))) < 1e-12
S = [s if s[0] > 0 else -s for s in S]
X = (-2.0, 0.0, 2.0)
R = (0.30, 0.20, 0.30)
F = 1.0

ALT = ("Three rows. In each, two large disks for oxygen sit left and right of a small disk for carbon, joined by springs. "
       "Row one: three equal arrows to the right. Row two: the outer arrows point toward the center and the carbon atom has none. "
       "Row three: the outer arrows point right and a longer one at the carbon atom points left.")


def spring(c, x0, x1, y):
    n = 10
    e = 0.16
    xs = np.linspace(x0 + e, x1 - e, n + 1)
    pts = [(x0, y), (xs[0], y)] + [((xs[i] + xs[i + 1]) / 2, y + (0.09 if i % 2 else -0.09)) for i in range(n)]
    c.path(pts + [(xs[-1], y), (x1, y)], color="muted", width=style.CTRL)


@figure("c8-sosc-co2", size=(4.3, 2.3), alt=ALT)
def molecule(c):
    names = (r"\lambda_1 = 0", r"\lambda_2 = 1", r"\lambda_3 = \frac{11}{3}")
    for k, y in enumerate((0.0, -1.25, -2.5)):
        for i in (0, 1):
            spring(c, X[i] + R[i], X[i + 1] - R[i + 1], y)
        for i in range(3):
            c.circle((X[i], y), R[i], color="ink", width=style.VECTOR, fill=tint("ink", 0.85 if i != 1 else 0.55))
            if abs(S[k][i]) > 1e-9:
                c.arrow((X[i], y + 0.45), (X[i] + F * S[k][i], y + 0.45), color="accent", width=style.CURVE)
        c.label((3.35, y), names[k], pos="right", gap=2)
