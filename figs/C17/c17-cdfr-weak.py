"""C17, Chapter 9, fig:cdfr-weak. The line a = 0 comes close to the cone S^2_+ without meeting it.

In the plane of the matrices [[a, 1], [1, c]], the cone S^2_+ is the region a c >= 1, a > 0. The program checks this
on a grid with the eigenvalues, checks that the points (0, c) are never in it, and checks that the smallest eigenvalue
of [[0, 1], [1, c]] is -2 / (c + (c^2 + 4)^{1/2}), which goes to 0. The short segments join (0, c) to (1/c, c), a point
of the region at distance 1/c.
"""

import numpy as np

from mhb.figlib import figure


def mat(a, c):
    return np.array([[a, 1.0], [1.0, c]])


for a in np.linspace(-1, 3, 41):
    for c in np.linspace(-1, 5, 61):
        inside = np.linalg.eigvalsh(mat(a, c)).min() >= -1e-12
        assert inside == (a > 0 and a * c >= 1 - 1e-12)
for c in (1.0, 2.0, 10.0, 100.0):
    lo = np.linalg.eigvalsh(mat(0.0, c)).min()
    assert lo < 0 and abs(lo + 2 / (c + np.sqrt(c * c + 4))) < 1e-12
    assert np.linalg.eigvalsh(mat(1 / c, c)).min() >= -1e-12

C1 = 4.6
HYP = [(1 / c, c) for c in np.linspace(C1, 1 / 3.2, 200)]
ALT = ("Axes a across and c up. The region above the branch of the hyperbola a c = 1 in the first quadrant is "
       "shaded and marked S^2_+. The c axis, the line a = 0, is drawn thick. Three short dashed segments join points "
       "of this line to the hyperbola, and they get shorter as c grows.")


@figure("c17-cdfr-weak", size=(3.0, 2.6), alt=ALT)
def weak(p):
    p.view(-0.7, 3.4, -0.7, 5.0)
    p.region(HYP + [(3.2, C1)], color="accent")
    p.curve(HYP, color="ink", width=0.8)
    p.axes(-0.5, 3.0, -0.5, 4.4, xlabel="a", ylabel="c", xticks=(1, 2), yticks=(1, 2, 3, 4), over=0.25)
    p.segment((0, -0.5), (0, 4.4), color="accent", width=1.6)
    for c in (1.5, 2.5, 3.8):
        p.segment((0, c), (1 / c, c), color="ink", width=0.6, dash="dashed")
    p.label((2.1, 3.2), r"\mathbb{S}^2_+", pos="center")
    p.label((1.8, 1 / 1.8), "a c = 1", pos="above right", gap=3)
    p.label((0, 3.5), "a = 0", pos="left", gap=4, color="accent")
