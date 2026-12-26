"""P5, Chapter 3, fig:shea-ruzsa. The triangle of the three differences of independent variables X, Y and Z.

X and Z are uniform on 0, ..., 3 and Y is uniform on 0, ..., 7. The program computes the entropies of the differences and
checks H(X - Z) + H(Y) <= H(X - Y) + H(Y - Z).
"""

import numpy as np

from mhb.figlib import FULL, figure


def difference(a, b):
    p = np.convolve(np.ones(a) / a, np.ones(b) / b)
    return float(-(p * np.log2(p)).sum())


XY, YZ, XZ = difference(4, 8), difference(8, 4), difference(4, 4)
assert np.allclose([XY, YZ, XZ], [3.328, 3.328, 2.656], atol=5e-4) and XZ + 3 <= XY + YZ

ALT = ("A triangle. The lower corners are X and Z, each with the entropy 2, and the upper corner is Y with the entropy 3. "
       "The side from X to Y has the label X - Y with the entropy 3.328, the side from Y to Z has Y - Z with 3.328, and "
       "the lower side has X - Z with 2.656.")


@figure("p5-shea-ruzsa", size=(0.8 * FULL, 2.1), alt=ALT)
def ruzsa(c):
    x, y, z = (0, 0), (2.2, 2.0), (4.4, 0)
    c.segment(x, y, color="ink", width=1)
    c.segment(y, z, color="ink", width=1)
    c.segment(x, z, color="accent", width=1.6)
    for p, text, pos in ((x, "H(X) = 2", "left"), (y, "H(Y) = 3", "above"), (z, "H(Z) = 2", "right")):
        c.point(p, text, pos=pos, r=2.6, size="footnotesize")
    c.label((1.1, 1.0), "H(X - Y) = 3.328", pos="above left", size="footnotesize", gap=4)
    c.label((3.3, 1.0), "H(Y - Z) = 3.328", pos="above right", size="footnotesize", gap=4)
    c.label((2.2, 0), "H(X - Z) = 2.656", pos="below", size="footnotesize", gap=5, color="accent")
